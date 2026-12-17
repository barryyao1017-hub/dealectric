import sys,time,re,json
sys.path.insert(0,'tools'); import codesweep as C
names=['Elite 200 V2+Charger 1','Elite 200 V2 + 200W Solar','Elite 200 V2 + Charger 2','Elite 200 V2+200W+Charger 1','Elite 200 V2+350W Solar','Elite 200 V2+2*200W Solar','Elite 200 V2+2*350W Solar','BLUETTI Elite 200 V2']
t=C.Tab('https://www.bluettipower.com/products/elite-200-v2-portable-power-station')
try:
    time.sleep(12)
    for n in names:
        js="""(()=>{const n=%s; const els=[...document.querySelectorAll('*')].filter(e=>e.children.length==0 && e.textContent.trim()===n);
        for(const e of els){let p=e; for(let i=0;i<4;i++){p=p.parentElement;} if((p.className||'').toString().includes('bg-neutral-100')){ e.click(); return 'clicked';}} return 'notfound'})()""" % json.dumps(n)
        r=t.eval(js); time.sleep(4)
        txt=t.eval("document.body.innerText")
        i=txt.find('Photos'); j=txt.find('Price Guarantee'); seg=txt[i:j]
        lines=[l.strip() for l in seg.split('\n') if l.strip()]
        k=[x for x,l in enumerate(lines) if 'Reward BLUETTI BUCKS' in l]
        print('=====',n,r,time.strftime('%H:%M',time.gmtime()), t.eval("location.href"))
        print(' HEAD:', ' / '.join(lines[3:k[0]+1] if k else lines[:20])[:1500])
        # the option block for n
        if k:
            opts=lines[k[0]+1:]
            x=opts.index(n) if n in opts else -1
            print(' OPT :', ' / '.join(opts[x:x+6]) if x>=0 else opts)
        m=re.search(r'Your System(.{0,500})',txt,re.S)
        print(' SYS :', m.group(1).replace('\n',' / ')[:400] if m else None)
finally:
    t.close()
