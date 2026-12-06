import sys,json,subprocess
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
def get(u):
    r=subprocess.run(['curl','-sL','-A',UA,'-w','\n%{http_code} %{url_effective}',u],capture_output=True,text=True)
    body,_,tail=r.stdout.rpartition('\n'); return body,tail
for u in sys.argv[1:]:
    b,t=get(u)
    print('==',u,'->',t)
    try: j=json.loads(b)
    except Exception as e: print('  not json',b[:200]); continue
    print('  title:',j['title'],'| handle',j['handle'],'| available',j['available'])
    for v in j['variants']:
        print('   ',v['id'],'|',v['title'],'| $%.2f'%(v['price']/100),'| compare',(v['compare_at_price'] or 0)/100,'| avail',v['available'],'| inv',v.get('inventory_quantity'),v.get('inventory_policy'),'| sku',v.get('sku'))
