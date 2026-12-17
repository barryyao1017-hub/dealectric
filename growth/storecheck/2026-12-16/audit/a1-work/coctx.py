# open URLs in a fresh isolated browser context, one tab at a time; print checkout summary lines
import sys,time,re
sys.path.insert(0,'tools'); import codesweep as C
W=sys.argv[0].rsplit('/',1)[0]
ctx=C.new_context()
try:
    for a in sys.argv[1:]:
        tag,url=a.split('=',1)
        t=C.Tab(url,context=ctx)
        try:
            time.sleep(14)
            print('=====',tag,time.strftime('%H:%M',time.gmtime()),'URL', t.eval("location.href")[:160]); print('TITLE', t.eval("document.title"))
            txt=t.eval("document.body.innerText")
            open(f'{W}/ctx-{tag}.txt','w').write(txt)
            seen=set()
            for l in txt.split('\n'):
                l=l.strip()
                if l and l not in seen and re.search(r'(?i)subtotal|discount|total|\$|USD|JPY|¥|saving|sold out|pre-?order|ships? |in stock|out of stock|add to cart|country|region',l) and len(seen)<60:
                    seen.add(l); print('  ',l[:200])
        finally:
            t.close()
finally:
    C.dispose_context(ctx)
