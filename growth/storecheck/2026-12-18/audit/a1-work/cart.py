import sys,time,json,os,re
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
os.makedirs('cart',exist_ok=True)
def test(host,variant,code,wait=14,label=None):
    ctx=C.new_context()
    url=f'https://{host}/cart/{variant}:1'+(f'?discount={code}' if code else '')
    try:
        t=C.Tab(url,context=ctx); time.sleep(wait)
        try:
            href=t.eval("location.href"); txt=t.eval("document.body?document.body.innerText:''") or ''
            if len(txt)<300: 
                time.sleep(6); txt=t.eval("document.body?document.body.innerText:''") or ''; href=t.eval("location.href")
        finally: t.close()
    finally:
        C.dispose_context(ctx)
    rec={'host':host,'variant':variant,'code':code,'href':href,'text':txt,'read_utc':time.strftime('%H:%M',time.gmtime())}
    json.dump(rec,open(f'cart/{label or host}_{variant}_{code}.json','w'))
    lines=[l.strip() for l in txt.split('\n') if l.strip()]
    keep=[]
    for i,l in enumerate(lines):
        if re.search(r'(\$|subtotal|total|discount|shipping|code|coupon|saving|pre-?order|ship|estimated|not valid|isn.t valid|unavailable|sold out|out of stock)',l,re.I) and len(l)<200:
            keep.append(l)
    print('##',host,variant,code,rec['read_utc'],href[:90])
    print('   '+' | '.join(keep)[:1500])
    return rec
if __name__=='__main__':
    test(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)
