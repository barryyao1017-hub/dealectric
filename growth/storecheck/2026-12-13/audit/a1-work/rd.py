import sys,time,json,datetime,os
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
W=os.path.dirname(os.path.abspath(__file__))
# args: lines "name url [jspath]"
for line in open(sys.argv[1]):
    p=line.split()
    if not p: continue
    name,url=p[0],p[1]; js=p[2] if len(p)>2 else None
    wait=float(os.environ.get('WAIT','9'))
    try:
        t=C.Tab(url); time.sleep(wait)
        out={'read_utc':datetime.datetime.utcnow().strftime('%H:%M'),'href':t.eval("location.href"),'title':t.eval("document.title"),
             'text':t.eval("document.body.innerText")}
        if js:
            out['js']=t.eval(f"fetch('{js}').then(r=>r.text())")
        t.close()
    except Exception as e:
        out={'err':repr(e)}
        try: t.close()
        except: pass
    json.dump(out,open(f'{W}/rd/{name}.json','w'))
    print(name,out.get('read_utc'),out.get('href'),'|',(out.get('title') or '')[:80],'|',len(out.get('text') or ''),out.get('err',''))
