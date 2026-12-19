import rd,json,sys,time,os,re,hashlib
os.makedirs('render',exist_ok=True)
def render(url,wait=9,key=None,js=None):
    key=key or hashlib.md5(url.encode()).hexdigest()[:10]
    t=rd.tab(url,wait)
    try:
        href=t.eval("location.href"); title=t.eval("document.title")
        if js: 
            try: t.eval(js); time.sleep(3)
            except Exception as e: print('js err',e)
        txt=t.eval("document.body?document.body.innerText:''") or ''
    finally:
        t.close()
    rec={'url':url,'href':href,'title':title,'read_utc':rd.now(),'text':txt}
    json.dump(rec,open('render/'+key+'.json','w'))
    return rec
def clip(txt,anchor=None,n=1500,before=200):
    lines=[l.strip() for l in txt.split('\n') if l.strip()]
    s='\n'.join(lines)
    i=0
    if anchor:
        m=re.search(anchor,s,re.I)
        if m: i=max(0,m.start()-before)
    return s[i:i+n]
if __name__=='__main__':
    url=sys.argv[1]; anchor=sys.argv[2] if len(sys.argv)>2 else None; n=int(sys.argv[3]) if len(sys.argv)>3 else 1500
    r=render(url)
    print(r['read_utc'],r['href'],'|',r['title']); print(clip(r['text'],anchor,n))
