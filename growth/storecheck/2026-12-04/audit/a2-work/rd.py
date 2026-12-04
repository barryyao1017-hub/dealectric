"""Open one background tab in the agent Chrome, run JS, print, close.  usage: rd.py URL WAIT 'js' ['js' ...]"""
import sys,time,json,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
url,wait=sys.argv[1],float(sys.argv[2])
t=C.Tab(url)
try:
    time.sleep(wait)
    print('READ_UTC',datetime.datetime.utcnow().strftime('%H:%M:%S'))
    print('HREF',t.eval('location.href')); print('TITLE',t.eval('document.title'))
    for js in sys.argv[3:]:
        try:
            r=t.eval(js)
            print(r if isinstance(r,str) else json.dumps(r,ensure_ascii=False))
        except Exception as e: print('ERR',e)
        print('-----')
finally:
    t.close()
