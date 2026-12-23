(async()=>{const els=[...document.querySelectorAll('*')].filter(e=>e.children.length<6&&/Elite 200 V2 \+ 200W Solar/.test(e.innerText||'')&&(e.innerText||'').length<80);
const el=els[els.length-1]; if(!el) return 'no option'; el.click(); await new Promise(r=>setTimeout(r,4000));
const t=document.body.innerText; const i=t.indexOf('Power Beyond Boundaries'); return location.href+'\n'+t.slice(0,3000).replace(/\n+/g,' | ')})()
