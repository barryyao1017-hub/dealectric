# usage: python3.12 cr.py <url> <wait_s> <js-expression-file or '-'>
import sys,time,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
url=sys.argv[1]; w=float(sys.argv[2]); js=open(sys.argv[3]).read() if len(sys.argv)>3 and sys.argv[3]!='-' else "document.body.innerText.slice(0,5000)"
t=C.Tab(url)
try:
    time.sleep(w)
    print('HREF',t.eval("location.href")); print('TITLE',t.eval("document.title"))
    r=t.eval(js)
    print(r if isinstance(r,str) else json.dumps(r,indent=1))
finally:
    t.close()
