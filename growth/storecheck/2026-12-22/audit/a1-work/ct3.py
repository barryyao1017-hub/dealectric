import sys,time,re,urllib.parse as U
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
url,code=sys.argv[1],sys.argv[2]; host=U.urlparse(url).hostname
t=C.Tab('about:blank')
def lines():
    txt=t.eval('document.body.innerText'); L=[l.strip() for l in txt.split('\n') if l.strip()]
    return [l for l in L if re.search(r'(discount|subtotal|total|code|\$|valid|eligible|isn|unable|enter a|applied|off)',l,re.I) and len(l)<200 and 'security code' not in l.lower() and 'news and offers' not in l.lower()][:30]
try:
    t.call('Network.enable'); t.fresh_cart(host)
    t.call('Page.navigate',url=url); time.sleep(18)
    print('HREF',t.eval('location.href'))
    print('BEFORE:',' / '.join(lines()))
    ok=t.eval("""(()=>{const inp=[...document.querySelectorAll('input')].find(i=>/discount|reduction/i.test((i.name||'')+(i.id||'')+(i.placeholder||'')+(i.getAttribute('aria-label')||'')));if(!inp)return 'no input';inp.scrollIntoView();inp.focus();inp.select&&inp.select();return 'focused '+inp.name})()""")
    print(ok)
    if ok.startswith('focused'):
        t.call('Input.insertText',text=code); time.sleep(1)
        print(t.eval("""(()=>{const inp=document.activeElement;const form=inp.closest('form');const btn=(form?[...form.querySelectorAll('button')]:[]).find(b=>/apply/i.test(b.innerText+(b.getAttribute('aria-label')||'')))||[...document.querySelectorAll('button')].find(b=>/^apply$/i.test(b.innerText.trim()));if(btn){btn.click();return 'clicked, value='+inp.value}return 'nobtn value='+inp.value})()"""))
        time.sleep(8)
        print('AFTER:',' / '.join(lines()))
finally:
    t.close()
