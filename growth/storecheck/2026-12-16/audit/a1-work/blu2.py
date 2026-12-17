import sys,time,re,json
sys.path.insert(0,'tools'); import codesweep as C
t=C.Tab('https://www.bluettipower.com/products/elite-200-v2-charger-1-dc-input-cable')
try:
    time.sleep(12)
    print(time.strftime('%H:%M',time.gmtime()), t.eval("location.href"))
    # find option elements: elements whose text starts with an option name and contains US$
    js=r"""
    (()=>{const names=['BLUETTI Elite 200 V2','Elite 200 V2+350W Solar','Elite 200 V2+2*200W Solar','Elite 200 V2 + 200W Solar','Elite 200 V2+2*350W Solar','Elite 200 V2 + Charger 2','Elite 200 V2 + B500K + Charger 2 + DC Hub','Elite 200 V2+Charger 1','Elite 200 V2+200W+Charger 1'];
    const out=[];
    for(const n of names){
      const els=[...document.querySelectorAll('*')].filter(e=>e.children.length==0 && e.textContent.trim()===n);
      out.push([n, els.map(e=>{let p=e; for(let i=0;i<4;i++){p=p.parentElement;} return (p.className||'').toString().slice(0,200)+' ## '+p.innerText.replace(/\n+/g,' / ').slice(0,200)})]);
    }
    return JSON.stringify(out,null,1)})()
    """
    print(t.eval(js))
finally:
    t.close()
