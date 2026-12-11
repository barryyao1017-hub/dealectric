(async()=>{const out={};
const c=await (await fetch('/cart.js')).json(); out.cart_currency=c.currency;
for(const h of ['ugreen-nasync-dxp480t-plus-nas-storage','ugreen-idx6011-32gb-ai-nas','ugreen-nasync-dxp6800-ultra-nas-storage','ugreen-nasync-dxp8800-plus-nas-storage']){
 const d=await (await fetch('/products/'+h+'.js')).json();
 out[h]={title:d.title,avail:d.available,variants:d.variants.map(v=>[v.id,v.title,v.price/100,(v.compare_at_price||0)/100,v.available,v.sku])};
 const r=await fetch('/products/'+h,{redirect:'follow'}); const t=await r.text();
 out[h].html_url=r.url; out[h].html_status=r.status; out[h].len=t.length;
 const doc=new DOMParser().parseFromString(t,'text/html'); doc.querySelectorAll('script,style,noscript,svg').forEach(e=>e.remove());
 const txt=doc.body.innerText||doc.body.textContent; const tt=txt.replace(/\s+/g,' ');
 out[h].lang=doc.documentElement.lang;
 const m=[...tt.matchAll(/(.{0,120})(sold out|out of stock|pre-?order|ships? (by|in|from|within|on)|shipping starts|delivery|deliver|in stock|notify me|estimated)(.{0,160})/gi)].slice(0,14).map(x=>x[0]);
 out[h].notices=m;
 const pm=[...tt.matchAll(/(.{0,60})\$\s?[0-9][0-9,]*\.?[0-9]*(.{0,40})/g)].slice(0,10).map(x=>x[0]);
 out[h].prices=pm;
}
return JSON.stringify(out,null,1)})()
