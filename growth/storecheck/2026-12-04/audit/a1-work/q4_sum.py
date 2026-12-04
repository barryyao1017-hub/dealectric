import json,os,re
ap=json.load(open('ap_variants.json'))
R={r['buy'][0].rsplit('/',1)[1]:r for r in json.load(open('bf_rows.json'))}
res={}
for line in open('q4.tsv'):
    k,u=line.rstrip('\n').split('\t')
    if not os.path.exists(f'chrome/{k}.json'): continue
    o=json.load(open(f'chrome/{k}.json')); t=o.get('text') or ''
    slug=k.replace('co_ap_','')
    claim=R[slug]['after'].split(' // ')[0]+' / '+R[slug]['code'].split(' // ')[0] if slug in R else ''
    r={'utc':o.get('utc'),'url':u}
    if 'SOLD OUT' in t or 'Out of stock' in t:
        i=t.find('Out of stock'); r['soldout']=re.sub(r'\n+',' | ',t[i:i+260])
    else:
        m=re.search(r'Subtotal(?: · \d+ items)?\n(\$[\d,.]+)',t); tot=re.search(r'Total\nUSD\n(\$[\d,.]+)',t)
        d=re.search(r'Order discount\n(.+?)\n− (\$[\d,.]+)',t) or re.search(r'Discount code\n(\S+) \(-(\$[\d,.]+)\)',t)
        sv=re.search(r'TOTAL SAVINGS\n(\$[\d,.]+)',t)
        item=re.search(r'Quantity\n1\n\n?(.+?)\n\n?(.+?)\n',t)
        r.update(sub=m and m.group(1),disc=d and [d.group(1),d.group(2)],total=tot and tot.group(1),savings=sv and sv.group(1))
        i=t.find('Order summary'); r['raw']=re.sub(r'\n+',' | ',t[i:i+700])
    res[k]=r
    ok=''
    if slug in R and not r.get('soldout'):
        ok='OK' if r.get('total') and r['total']==R[slug]['after'].split(' // ')[0] else 'MISMATCH'
    print(k,r['utc'],'SOLDOUT '+r['soldout'][:200] if r.get('soldout') else (r['sub'],r['disc'],r['total']),'| claim',claim,ok)
json.dump(res,open('q4_res.json','w'),indent=1)
