import sys,time,re
sys.path.insert(0,'tools'); import codesweep as C
url=sys.argv[1]; tag=sys.argv[2]
t=C.Tab(url)
try:
    time.sleep(float(sys.argv[3]) if len(sys.argv)>3 else 14)
    print(time.strftime('%H:%M',time.gmtime()),'URL', t.eval("location.href")[:150]); print('TITLE', t.eval("document.title"))
    txt=t.eval("document.body.innerText")
    open(f'{sys.argv[0].rsplit("/",1)[0]}/co-{tag}.txt','w').write(txt)
    lines=[l.strip() for l in txt.split('\n') if l.strip()]
    # print summary part: from first line containing 'Subtotal' -10 to +15, plus any discount-ish lines
    for i,l in enumerate(lines):
        if re.search(r'(?i)subtotal|discount|total|\$|USD|JPY|¥|saving|code|ship',l): print('  ',l[:200])
finally:
    t.close()
