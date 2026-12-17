"""cart.py <url> <wait_s> <outfile> : open a cart permalink in a fresh isolated context (background tab), save the checkout text. No details entered."""
import sys,time,json,datetime,re
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
url,wait,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]
ctx=C.new_context()
t=C.Tab(url,context=ctx)
try:
    time.sleep(wait)
    href=t.eval("location.href")
    print(datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC'),'href:',href[:160],'| title:',t.eval("document.title"))
    txt=t.eval("document.body.innerText") or ''
    open(out,'w').write(txt)
    lines=[l.strip() for l in txt.split('\n') if l.strip()]
    keep=[i for i,l in enumerate(lines) if re.search(r'\$|discount|subtotal|total|shipping|code|pre-?order|ships|sold out|savings|off',l,re.I)]
    shown=set()
    for i in keep:
        for j in (i-1,i):
            if j>=0 and j not in shown: shown.add(j); print('  ',lines[j][:200])
finally:
    t.close(); C.dispose_context(ctx)
