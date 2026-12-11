"""rd.py URL [wait] [js ...] : open URL in a background tab in Agent Chrome, print href/title and each js result, close."""
import sys,time,json,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
url=sys.argv[1]; wait=float(sys.argv[2]) if len(sys.argv)>2 else 8
t=C.Tab(url)
try:
    time.sleep(wait)
    print('UTC',datetime.datetime.utcnow().strftime('%H:%M:%S'))
    print('HREF',t.eval("location.href")); print('TITLE',t.eval("document.title"))
    for js in sys.argv[3:]:
        try:
            r=t.eval(js)
            print(r if isinstance(r,str) else json.dumps(r,ensure_ascii=False))
        except Exception as e: print('ERR',e)
        print('-----')
finally:
    t.close()
