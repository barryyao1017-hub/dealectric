import rd,json,re,sys,time,urllib.parse,os
d=json.load(open('golinks.json'))
SKIP={'store.creality.com','us.store.bambulab.com'}
byhost={}
for s,v in d.items():
    mu=v['merchant_url']; st=v['store']
    if 'sjv.io' in st: st=mu
    u=urllib.parse.urlparse(mu)
    if u.netloc in SKIP: continue
    m=re.search(r'/products/([^/?#]+)',u.path); handle=urllib.parse.unquote(m.group(1)) if m else None
    var=urllib.parse.parse_qs(u.query).get('variant',[None])[0]
    cm=re.search(r'/cart/(\d+):',st); cartvar=cm.group(1) if cm else None
    rm=re.search(r'redirect=([^&]+)',st)
    if rm:
        r=urllib.parse.unquote(rm.group(1)); vm=re.search(r'variant=(\d+)',r); 
        if vm: var=var or vm.group(1)
    byhost.setdefault(u.netloc,[]).append({'slug':s,'handle':handle,'variant':var,'cartvar':cartvar,'path':u.path})
only=sys.argv[1:] 
JS=r"""
(async()=>{const h=%s;const out={};
try{const r=await fetch('/products/'+encodeURIComponent(h)+'.js',{credentials:'include'});out.js_status=r.status;out.js_url=r.url;
 if(r.ok){const p=await r.json();out.title=p.title;out.handle=p.handle;out.available=p.available;out.tags=p.tags;out.type=p.type;
  out.variants=p.variants.map(v=>({id:v.id,title:v.title,price:v.price,cmp:v.compare_at_price,available:v.available,sku:v.sku}));}}
catch(e){out.js_err=String(e)}
try{const r=await fetch('/products/'+encodeURIComponent(h),{credentials:'include'});out.html_status=r.status;out.html_url=r.url;
 const t=await r.text();out.html_len=t.length;
 const vis=t.replace(/<script[\s\S]*?<\/script>/gi,' ').replace(/<style[\s\S]*?<\/style>/gi,' ').replace(/<noscript[\s\S]*?<\/noscript>/gi,' ').replace(/<svg[\s\S]*?<\/svg>/gi,' ').replace(/<[^>]*>/g,' ').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&').replace(/\s+/g,' ');
 out.vis_len=vis.length;
 const re=/(pre[- ]?order|preorder|ships? (by|on|in|from|around|within|before|after|approximately|out)|shipping (starts|begins|from|date|around|on|in)|expected to (ship|begin|be)|estimated to ship|estimated (shipping|delivery|ship)|dispatch|back[- ]?order|sold out|out of stock|coming soon|notify me|begin shipping|start shipping|be shipped|shipped (by|on|from|in|around|before|within)|deliver(y|ed) (in|within|time|by)|in stock|unavailable)/ig;
 const seen=new Set();const sn=[];let m;
 while((m=re.exec(vis))&&sn.length<40){const a=Math.max(0,m.index-100),b=Math.min(vis.length,m.index+160);
  const s=vis.slice(a,b).trim();const k=vis.slice(m.index,m.index+60);if(!seen.has(k)){seen.add(k);sn.push(s);}}
 out.snips=sn;
 const scr=(t.match(/<script[\s\S]*?<\/script>/gi)||[]).join(' ');
 const re2=/(ships? (by|on|around|before|after|approximately)|expected to (ship|begin)|estimated to ship|pre-?order[^"<]{0,60}(20\d\d|Jan|Feb|Mar|Dec)|(Jan|Feb|Mar|Dec)[a-z]*\.? \d{1,2}[^"<]{0,40}(ship|deliver))/ig;
 const sn2=[];const seen2=new Set();
 while((m=re2.exec(scr))&&sn2.length<12){const a=Math.max(0,m.index-80),b=Math.min(scr.length,m.index+140);const s=scr.slice(a,b).replace(/\s+/g,' ');const k=scr.slice(m.index,m.index+50);if(!seen2.has(k)){seen2.add(k);sn2.push(s);}}
 out.snips_script=sn2;
 const pm=vis.match(/\$\s?[\d,]+(\.\d\d)?/g);out.vis_prices=pm?pm.slice(0,12):[];
 const cc=t.match(/"currency":"([A-Z]{3})"/)||t.match(/Shopify\.currency\s*=\s*\{"active":"([A-Z]{3})"/);out.currency=cc?cc[1]:null;
 const co=t.match(/Shopify\.country\s*=\s*"([A-Z]{2})"/);out.country=co?co[1]:null;
}catch(e){out.html_err=String(e)}
return JSON.stringify(out)})()
"""
os.makedirs('shop',exist_ok=True)
for host,items in byhost.items():
    if only and host not in only: continue
    t=rd.tab('https://'+host+'/cart.js',5)
    try:
        for it in items:
            f='shop/'+it['slug']+'.json'
            if os.path.exists(f): continue
            try:
                r=json.loads(t.eval(JS%json.dumps(it['handle'])))
            except Exception as e:
                r={'err':str(e)}
            r.update(it); r['host']=host; r['read_utc']=rd.now()
            json.dump(r,open(f,'w'),indent=1)
            print(host,it['slug'],r.get('js_status'),r.get('html_status'),r.get('currency'),r.get('country'),flush=True)
            time.sleep(1.2)
    finally:
        t.close()
