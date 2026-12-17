import sys,time,re
sys.path.insert(0,'tools'); import codesweep as C
for h in sys.argv[1:]:
    t=C.Tab('https://www.bluettipower.com/products/'+h)
    try:
        time.sleep(10)
        txt=t.eval("document.body.innerText")
        open(f'{sys.argv[0].rsplit("/",1)[0]}/blur-{h}.txt','w').write(txt)
        i=txt.find('Photos'); j=txt.find('Price Guarantee')
        seg=txt[i:j]
        print('=====',h, time.strftime('%H:%M',time.gmtime()), t.eval("location.href"))
        lines=[l.strip() for l in seg.split('\n') if l.strip()]
        # header: first 12 lines, then notice lines and options
        print(' HEAD:', ' / '.join(lines[:9]))
        for k,l in enumerate(lines):
            if re.search(r'(?i)ship|pre-?order|presale|pre-sale|sold|stock|\*',l): print('  NOTE:',l[:250])
        k=[n for n,l in enumerate(lines) if 'Reward BLUETTI BUCKS' in l]
        if k: print(' OPTS:', ' / '.join(lines[k[0]:]))
        print(' CASH:', re.findall(r'Cash Price\s*\n\s*(US\$[\d,.]+)',txt), re.findall(r'(Buy Now|Pre-?order[^\n]*|Add to Cart|Sold Out|Notify[^\n]*)',txt[j:j+600]))
    finally:
        t.close()
