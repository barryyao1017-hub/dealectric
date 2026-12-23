import sys,json,urllib.request,time
urllib.request.install_opener(urllib.request.build_opener(urllib.request.ProxyHandler({"http":"http://127.0.0.1:8899","https":"http://127.0.0.1:8899"})))
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
for u in sys.argv[1:]:
    time.sleep(5)
    base=u.split('?')[0]
    try:
        r=urllib.request.urlopen(urllib.request.Request(base+'.js',headers={'User-Agent':UA,'Accept':'application/json'}),timeout=30)
        d=json.loads(r.read())
    except Exception as e:
        print(u,'ERR',e); continue
    print('==',u,'|',d['title'],'| available',d.get('available'))
    for v in d['variants']:
        print('  ',v['id'],'|',v['title'],'| $%.2f'%(v['price']/100),'| cmp',(v.get('compare_at_price') or 0)/100,'| avail',v['available'])
