import json,glob,re,sys,urllib.parse as U,os
K=json.load(open('chrome_keys.json'))
R={r['buy'][0].rsplit('/',1)[1]:r for r in json.load(open('bf_rows.json'))}
pat=re.compile(r'stock|sold|ship|pre-?order|notify|deliver|unavailable|coming soon|back ?order|dispatch|weeks|add to cart|buy now|\$\d',re.I)
hosts=sys.argv[1:]
for k,v in sorted(K.items(), key=lambda kv: kv[1]['url']):
    u=v['url']
    if not any(h in u for h in hosts): continue
    if not os.path.exists(f'chrome/{k}.json'): print('MISSING',u); continue
    o=json.load(open(f'chrome/{k}.json'))
    mv=U.parse_qs(U.urlparse(u).query).get('variant',[None])[0]
    print('#####',v['slugs'],'utc',o.get('utc'),'\n  href:',o.get('href'),'| title:',(o.get('title') or '')[:90])
    for s in v['slugs']:
        if s in R: print('  CLAIM:',R[s]['name'],'|',R[s]['price'],'|',R[s]['code'],'|',R[s]['after'])
    try:
        js=json.loads(o['js'])
        for x in js['variants']:
            mark='*' if (mv and str(x['id'])==mv) or (not mv and x is js['variants'][0]) else ' '
            if mark=='*' or len(js['variants'])<=6: print('  js',mark,x['id'],x['title'][:60],x['price']/100,x['available'])
    except Exception as e: print('  js:',str(o.get('js'))[:60])
    L=[l.strip() for l in (o.get('text') or '').split('\n') if l.strip()]
    n=0
    for i,l in enumerate(L[:230]):
        if pat.search(l) and len(l)<170:
            print('     ',i,l); n+=1
            if n>28: break
