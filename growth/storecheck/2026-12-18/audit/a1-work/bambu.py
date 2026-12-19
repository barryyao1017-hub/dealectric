import rd,json,time,re
T=[('https://us.store.bambulab.com/products/a1','A1'),('https://us.store.bambulab.com/products/a1-mini?skr=yes','A1 mini Combo'),('https://us.store.bambulab.com/products/h2d','H2D'),
('https://us.store.bambulab.com/products/h2s','H2S'),('https://us.store.bambulab.com/products/p2s','P2S'),('https://us.store.bambulab.com/products/x2d','X2D')]
out={}
for url,name in T:
    t=rd.tab(url,11)
    try:
        n=t.eval("(()=>{const name=%s;const c=[...document.querySelectorAll('div,span,button,label,p,li,a')].filter(e=>e.children.length==0&&e.textContent.trim()===name);c.forEach(e=>{try{e.click()}catch(x){}});return c.length})()"%json.dumps(name))
        time.sleep(4)
        txt=t.eval("document.body.innerText"); href=t.eval('location.href')
    finally: t.close()
    L=[l.strip() for l in txt.split('\n') if l.strip()]
    idx=[i for i,l in enumerate(L) if re.search(r'^(Add to Cart|Notify Me|RESTOCKING|Backorder|Pre-order)',l)]
    tail=' / '.join(L[max(0,idx[-1]-7):idx[-1]+2]) if idx else ' / '.join(L[-12:])
    out[name]={'url':url,'href':href,'clicked':n,'tail':tail,'read_utc':rd.now(),'text':txt}
    print('==',name,rd.now(),'clicked',n,href[:90]); print('   ',tail[:330])
    etd=[l for l in L if re.match(r'^(ETD|ETA)',l)]; print('    ETD lines:',etd[:4])
json.dump(out,open('bambu_variants.json','w'))
