"""Read store pages in ONE background tab of the agent's Chrome (9222). usage: chrome_read.py <listfile of 'key<TAB>url'> [wait]"""
import sys,time,json,os
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
def read(t,url,wait=6):
    t.call("Page.navigate",url=url)
    time.sleep(wait)
    end=time.time()+25; last=-1
    while time.time()<end:
        try:
            rs=t.eval("document.readyState"); n=t.eval("document.body?document.body.innerText.length:0")
        except Exception as e:
            time.sleep(1); continue
        if rs=='complete' and n==last and n>200: break
        last=n; time.sleep(1.5)
    out={'url':url,'utc':time.strftime('%H:%M',time.gmtime())}
    for k,js in (('href','location.href'),('title','document.title'),('text','document.body.innerText')):
        try: out[k]=t.eval(js)
        except Exception as e: out[k]='ERR '+str(e)[:200]
    return out
def shopjs(t,handle_path):
    js="fetch(%s,{credentials:'include'}).then(r=>r.status==200?r.text():('HTTP '+r.status))"%json.dumps(handle_path)
    try: return t.eval(js)
    except Exception as e: return 'ERR '+str(e)[:200]
if __name__=='__main__':
    items=[l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip()]
    wait=float(sys.argv[2]) if len(sys.argv)>2 else 6
    t=C.Tab('about:blank')
    try:
        for key,url in items:
            fn=f'chrome/{key}.json'
            if os.path.exists(fn): continue
            try:
                o=read(t,url,wait)
                if '/products/' in url:
                    p=url.split('?')[0]
                    from urllib.parse import urlparse
                    o['js']=shopjs(t,urlparse(p).path+'.js')
            except Exception as e:
                o={'url':url,'err':str(e)[:300]}
                try: t.close()
                except Exception: pass
                t=C.Tab('about:blank')
            json.dump(o,open(fn,'w'))
            print(key, o.get('href','')[:90], len(o.get('text','') or ''), (o.get('js') or '')[:30].replace('\n',' '), flush=True)
    finally:
        t.close()
