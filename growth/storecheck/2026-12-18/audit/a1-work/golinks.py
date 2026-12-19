import re,json,subprocess,urllib.parse,sys,time
pages=[l.strip() for l in open('../a1.txt') if l.strip()]
offers={p['id']:p for p in json.load(open('offers.json'))['products']}
slugs={}
for pg in pages:
    h=open(pg+'.html').read()
    for s in sorted(set(re.findall(r'https://dealectric\.com/go/([a-z0-9\-]+)',h))):
        slugs.setdefault(s,[]).append(pg)
print(len(slugs),'distinct go slugs',file=sys.stderr)
out={}
for s in slugs:
    r=subprocess.run(['curl','-s','-o','/dev/null','-A','Mozilla/5.0 (compatible; dealectric-linkcheck-bot/1.0)','-w','%{http_code} %{redirect_url}','https://dealectric.com/go/'+s],capture_output=True,text=True).stdout
    code,_,loc=r.partition(' ')
    store=None
    if loc:
        u=urllib.parse.urlparse(loc); q=urllib.parse.parse_qs(u.query)
        for k in('ued','url','murl'):
            if k in q: store=q[k][0]; break
        if store is None: store=loc
    mu=offers.get(s,{}).get('offer',{}).get('merchant_url')
    out[s]={'pages':slugs[s],'code':code,'loc':loc,'store':store,'merchant_url':mu}
    time.sleep(0.15)
json.dump(out,open('golinks.json','w'),indent=1)
