import render as R,json,os,sys
d=json.load(open('golinks.json'))
urls={}
for s,v in d.items():
    mu=v['merchant_url']
    if 'creality' in mu or 'bambulab' in mu: urls.setdefault(mu,[]).append(s)
for u,slugs in urls.items():
    key='cb_'+slugs[0]
    if os.path.exists('render/'+key+'.json'): continue
    try:
        r=R.render(u,12,key=key); print(key,r['read_utc'],len(r['text']),r['href'],flush=True)
    except Exception as e: print('ERR',key,e,flush=True)
json.dump({u:s for u,s in urls.items()},open('cb_urls.json','w'),indent=1)
