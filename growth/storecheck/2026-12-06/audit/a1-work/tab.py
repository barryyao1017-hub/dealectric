import sys,time,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
def read(url,wait=8,js=None,n=6000):
    t=C.Tab(url)
    try:
        time.sleep(wait)
        out={'href':t.eval("location.href"),'title':t.eval("document.title"),'utc':time.strftime('%H:%M:%S',time.gmtime())}
        out['text']=t.eval(js or f"document.body.innerText.slice(0,{n})")
        return out
    finally:
        t.close()
if __name__=='__main__':
    url=sys.argv[1]; wait=float(sys.argv[2]) if len(sys.argv)>2 else 8; n=int(sys.argv[3]) if len(sys.argv)>3 else 5000
    o=read(url,wait,n=n); print(o['utc'],o['href']); print(o['title']); print(o['text'])
