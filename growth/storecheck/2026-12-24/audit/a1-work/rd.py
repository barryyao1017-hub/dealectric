import sys,time,json,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M:%SZ')
def read(url,wait=8,js=None,n=4000,name=None):
    t=C.Tab(url)
    try:
        time.sleep(wait)
        r={'t':now(),'url':t.eval('location.href'),'title':t.eval('document.title'),'text':t.eval('document.body.innerText')}
        if js: r['js']=t.eval(js)
        if name: open(name,'w').write(json.dumps(r))
        return r
    finally: t.close()
