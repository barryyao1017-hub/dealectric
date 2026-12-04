import sys,time,json,os
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
from chrome_read import read
out={}
def utc(): return time.strftime('%H:%M:%S',time.gmtime())
t=C.Tab('about:blank')
try:
    # 1. P1800 + SP037 product page again
    o=read(t,'https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel',6)
    o['js']=t.eval("fetch('/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel.js').then(r=>r.text())")
    # 2. cart add attempt, then remove own line
    o['add']=t.eval("""fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({items:[{id:48279304044697,quantity:1}]})}).then(async r=>({status:r.status,body:(await r.text()).slice(0,600)}))""")
    o['add_utc']=utc()
    if isinstance(o['add'],dict) and o['add'].get('status')==200:
        o['remove']=t.eval("""fetch('/cart/change.js',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({id:'48279304044697',quantity:0})}).then(async r=>({status:r.status,n:(await r.json()).item_count}))""")
    out['p1800_page']=o
    json.dump(out,open('chrome/q3.json','w'),indent=1)
    # 3. search page badges
    o=read(t,'https://iallpowers.com/search?q=R2500+V2+600W&type=product',6)
    o['cards']=t.eval("""JSON.stringify([...document.querySelectorAll('a[href*="/products/"]')].map(a=>{const c=a.closest('li,article,.card,.product-card,.grid__item')||a.parentElement; return {href:a.getAttribute('href').split('?')[0], txt:(c.innerText||'').replace(/\\s+/g,' ').slice(0,160)}}).filter(x=>x.txt).slice(0,40))""")
    out['search_r2500']=o
    # 7. EnergyPro anchors
    o=read(t,'https://www.bluettipower.com/products/3-energypro-6k-at1',6)
    o['anchors']=t.eval("""JSON.stringify([...document.querySelectorAll('a,button')].filter(a=>/order|consult|buy|cart/i.test(a.innerText||'')).map(a=>({t:(a.innerText||'').trim().slice(0,40),h:a.getAttribute('href')})).slice(0,20))""")
    out['energypro']=o
    # 8. SoundPro buttons
    for k,u in (('sp_shure','https://soundpro.com/products/shure-mv7-k'),('sp_samson','https://soundpro.com/products/samson-saq9u')):
        o=read(t,u,5)
        o['btn']=t.eval("""JSON.stringify([...document.querySelectorAll('form[action*="/cart/add"] button, button[name=add], .product-form__submit')].map(b=>({t:(b.innerText||'').trim(),d:b.disabled,vis:!!(b.offsetParent)})).slice(0,6))""")
        o['js']=t.eval("fetch(location.pathname+'.js').then(r=>r.status==200?r.text():('HTTP '+r.status))")
        o['badge']=t.eval("""JSON.stringify([...document.querySelectorAll('*')].filter(e=>e.children.length==0&&/^\\s*sold out\\s*$/i.test(e.textContent||'')).map(e=>({cls:e.className,vis:!!e.offsetParent})).slice(0,5))""")
        out[k]=o
    json.dump(out,open('chrome/q3.json','w'),indent=1)
finally:
    t.close()
print('done',utc())
