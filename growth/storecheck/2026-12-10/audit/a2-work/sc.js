(()=>{const b=document.body.innerText.replace(/\n\s*\n+/g,"\n");const t=b.replace(/\s+/g," ");
const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{return JSON.parse(s.textContent)}catch(e){return null}}).filter(Boolean).flat().filter(j=>j['@type']=='Product'||j['@type']=='ProductGroup').map(j=>({name:j.name,sku:j.sku,offers:j.offers,variants:(j.hasVariant||[]).map(v=>({name:v.name,sku:v.sku,offers:v.offers}))}));
const m=[...t.matchAll(/(.{0,100})(sold out|out of stock|pre-?order|ships? (by|in|from|within|on|around)|shipping starts|in stock|notify me|estimated|back in stock|delivery)(.{0,140})/gi)].slice(0,8).map(x=>x[0]);
const i=b.search(/\$\s?[0-9]/);
return JSON.stringify({ld:ld,notices:m,buy:b.slice(Math.max(0,i-300),i+900)},null,1)})()
