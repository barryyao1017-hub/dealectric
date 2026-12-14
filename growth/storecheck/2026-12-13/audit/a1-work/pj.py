import json,sys
for f in sys.argv[1:]:
    try: d=json.load(open(f))
    except Exception as e: print(f,'ERR',open(f).read()[:60]); continue
    print('==',f,'|',d['title'],'| avail',d.get('available'))
    for v in d['variants']:
        print('   ',v['id'],'|',v.get('title'),'|',v['price']/100,'| cmp',(v.get('compare_at_price') or 0)/100,'| avail',v.get('available'))
