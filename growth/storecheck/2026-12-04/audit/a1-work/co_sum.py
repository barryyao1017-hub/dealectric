import json,glob,os,re,sys
for line in open('q2.tsv'):
    k,u=line.rstrip('\n').split('\t')
    if not k.startswith(sys.argv[1] if len(sys.argv)>1 else 'ct_'): continue
    if not os.path.exists(f'chrome/{k}.json'): print(k,'PENDING'); continue
    o=json.load(open(f'chrome/{k}.json')); t=o.get('text','') or ''
    i=t.find('Order summary'); j=t.find('Out of stock')
    seg=t[i:] if i>=0 else (t[j:] if j>=0 else t[-900:])
    seg=re.sub(r'\n+',' | ',seg)
    seg=seg.replace('Shopping cart | Product image | Description | Quantity | Price | Quantity | ','').replace('Scroll for more items | ','').replace('Opens external website in a new window. | Opens in a new window. | Opens external website.','')
    print('=====',k,o.get('utc'),'|',(o.get('href') or '')[:70],'|',(o.get('title') or '')[:50]); print('   ',seg[:900])
