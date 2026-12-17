import sys,time,re,json
sys.path.insert(0,'tools'); import codesweep as C
url=sys.argv[1]; wait=float(sys.argv[2]) if len(sys.argv)>2 else 8
out=sys.argv[3] if len(sys.argv)>3 else None
t=C.Tab(url)
try:
    time.sleep(wait)
    print('URL', t.eval("location.href")); print('TITLE', t.eval("document.title"))
    txt=t.eval("document.body.innerText")
    if out: open(out,'w').write(txt)
    print('LEN',len(txt))
    pat=sys.argv[4] if len(sys.argv)>4 else r'(?i)(pre-?order|ship|sold out|out of stock|in stock|add to cart|\$\d)'
    seen=set()
    for line in txt.split('\n'):
        l=line.strip()
        if l and re.search(pat,l) and l not in seen:
            seen.add(l); print('  ',l[:300])
finally:
    t.close()
