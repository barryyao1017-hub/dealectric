import sys,time,json
sys.path.insert(0,'tools'); import codesweep as C
url=sys.argv[1]; out=sys.argv[2]; wait=float(sys.argv[3]) if len(sys.argv)>3 else 8
t=C.Tab(url)
try:
    time.sleep(wait)
    href=t.eval("location.href"); title=t.eval("document.title")
    txt=t.eval("document.body ? document.body.innerText : ''")
    open(out,'w').write(f"URL: {href}\nTITLE: {title}\nREAD_UTC: {time.strftime('%H:%M',time.gmtime())}\n\n{txt}")
    print(href,'|',title,'|',len(txt or ''))
finally:
    t.close()
