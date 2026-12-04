import sys,time,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
from chrome_read import read
out={}
t=C.Tab('about:blank')
try:
    o=read(t,'https://www.bougerv.com/cart/51532413927640:1?discount=ZZNOCODE',7); out['bv_arch2_nocode']=o
    o=read(t,'https://www.bluettipower.com/products/3-energypro-6k-at1',6)
    o['click']=t.eval("""(()=>{const b=[...document.querySelectorAll('a,button,div[role=button]')].find(e=>/^\\s*(Order Now|Buy Now)\\s*$/i.test(e.innerText||'')); if(!b) return 'no button'; b.click(); return 'clicked '+b.innerText.trim();})()""")
    time.sleep(6)
    o['after_href']=t.eval('location.href'); o['after_text']=t.eval('document.body.innerText.slice(0,3000)')
    out['energypro_click']=o
finally:
    t.close()
json.dump(out,open('chrome/q6.json','w'),indent=1)
