import sys,time,json,re,urllib.parse as U
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
url=sys.argv[1]; host=U.urlparse(url).hostname
t=C.Tab('about:blank')
try:
    t.call('Network.enable'); t.fresh_cart(host)
    t.call('Page.navigate',url=url); time.sleep(float(sys.argv[2]) if len(sys.argv)>2 else 18)
    print('HREF',t.eval('location.href'))
    txt=t.eval('document.body.innerText')
    L=[l.strip() for l in txt.split('\n') if l.strip()]
    keep=[l for i,l in enumerate(L) if re.search(r'(discount|subtotal|total|code|\$|USD|shipping|savings|off|applied|valid|eligible|enter)',l,re.I) and len(l)<200]
    print('\n'.join(keep[:45]))
finally:
    t.close()
