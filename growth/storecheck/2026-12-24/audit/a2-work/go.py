import json,subprocess,urllib.parse as U
P={p['id']:p for p in json.load(open('offers.json'))['products']}
for i in json.load(open('ids.json')):
    r=subprocess.run(['curl','-s','-o','/dev/null','-A','Mozilla/5.0 (compatible; dealectric-linkcheck-bot/1.0)','-w','%{http_code} %{redirect_url}','https://dealectric.com/go/'+i],capture_output=True,text=True).stdout
    code,loc=r.split(' ',1); q=U.parse_qs(U.urlsplit(loc).query)
    dest=next((q[k][0] for k in('ued','url','murl') if k in q),loc)
    m=P[i]['offer']['merchant_url']
    print(code,U.urlsplit(loc).netloc,i,'\n   ->',dest,'\n   MATCH' if dest.split('&clickref')[0]==m else '\n   merchant '+m)
