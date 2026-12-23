import sys,time,json,os
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
W=os.path.dirname(os.path.abspath(__file__)); cf=os.path.join(W,'ctx.txt')
if not os.path.exists(cf): open(cf,'w').write(C.new_context())
ctx=open(cf).read().strip()
url=sys.argv[1]; wait=float(sys.argv[2]) if len(sys.argv)>2 else 8
js=sys.argv[3] if len(sys.argv)>3 else "document.body.innerText.slice(0,5000)"
t=C.Tab(url,context=ctx)
try:
    time.sleep(wait)
    print('URL:',t.eval("location.href")); print('TITLE:',t.eval("document.title"))
    r=t.eval(js); print(r if isinstance(r,str) else json.dumps(r,indent=1))
finally: t.close()
