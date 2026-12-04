"""Open a Shopify cart permalink in a background tab (fresh cart cookies), print the checkout summary text, close. usage: co.py URL [wait]"""
import sys,time,json,datetime,urllib.parse,re
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
url=sys.argv[1]; wait=float(sys.argv[2]) if len(sys.argv)>2 else 12
host=urllib.parse.urlparse(url).hostname
t=C.Tab('about:blank')
try:
    t.call('Network.enable')
    t.fresh_cart(host)
    t.call('Page.navigate',url=url)
    time.sleep(wait)
    print('READ_UTC',datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S'))
    print('HREF',t.eval('location.href')[:160]); print('TITLE',t.eval('document.title'))
    txt=t.eval("document.body.innerText")
    txt=re.sub(r'\n\s*\n+','\n',txt or '')
    i=txt.find('Order summary')
    if i<0: i=txt.find('Shopping cart')
    print(txt[i:i+2500] if i>=0 else txt[:3000])
finally:
    t.close()
