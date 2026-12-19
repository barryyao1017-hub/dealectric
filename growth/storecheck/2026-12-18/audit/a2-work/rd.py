"""rd.py URL WAIT JS...  : open URL in a background minimized tab of the agent Chrome (own isolated context), wait, eval each JS, print, close.
A JS arg starting with 'sleep:' sleeps that many seconds; 'goto:URL' navigates the same tab."""
import sys,time,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
def read(url,wait,exprs,own=True):
    ctx=C.new_context() if own else None
    t=None
    out=[]
    try:
        t=C.Tab(url,context=ctx)
        time.sleep(wait)
        for e in exprs:
            if e.startswith('sleep:'): time.sleep(float(e[6:])); continue
            if e.startswith('goto:'):
                t.call('Page.navigate',url=e[5:]); time.sleep(wait); continue
            try: out.append(t.eval(e))
            except Exception as x: out.append('ERR '+str(x)[:300])
    finally:
        if t: t.close()
        if ctx: C.dispose_context(ctx)
    return out
if __name__=='__main__':
    url=sys.argv[1]; wait=float(sys.argv[2]); ex=sys.argv[3:] or ["location.href+' | '+document.title","document.body.innerText.slice(0,4000)"]
    print('read_utc',time.strftime('%H:%M',time.gmtime()))
    for o in read(url,wait,ex):
        print(o if isinstance(o,str) else json.dumps(o,indent=1)); print('-----')
