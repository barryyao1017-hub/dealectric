import json,subprocess,urllib.parse as U,re
o={p['id']:p for p in json.load(open('offers.json'))['products']}
for l in open('go.txt'):
    l=l.strip(); s=l.split('/')[-1]
    r=subprocess.run(['curl','-s','-o','/dev/null','-A','Mozilla/5.0 (compatible; dealectric-linkcheck-bot/1.0)','-w','%{http_code} %{redirect_url}',l],capture_output=True,text=True).stdout
    c,u=r.split(' ',1); q=U.parse_qs(U.urlparse(u).query); t=next((q[k][0] for k in('ued','url','murl','u') if k in q),u)
    p=o.get(s); f=(p or {}).get('offer') or {}
    print('##',s,c,U.urlparse(u).netloc,'\n  to:',t,'\n  offers:',json.dumps(f)[:900] if p else 'NOT IN OFFERS')
