"""rd.py <url> <wait_s> <outfile-prefix> [js-handle ...]  : open a background tab, save innerText, fetch <origin>/products/<handle>.js for each handle."""
import sys,time,json,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
url,wait,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]; handles=sys.argv[4:]
t=C.Tab(url)
try:
    time.sleep(wait)
    print(datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC'), 'href:',t.eval("location.href"),'| title:',t.eval("document.title"))
    txt=t.eval("document.body.innerText")
    open(out+'.txt','w').write(txt or '')
    print('text len',len(txt or ''))
    for h in handles:
        r=t.eval("fetch('/products/%s.js',{credentials:'include'}).then(r=>r.text().then(x=>r.status+'\\n'+x))"%h)
        st,body=r.split('\n',1)
        open(out+'.'+h[:40]+'.js','w').write(body)
        try:
            d=json.loads(body)
            print('##',h,'|',d['title'],'| avail',d['available'])
            for v in d['variants']:
                print('   ',v['id'],'|',v['title'],'|',v['price']/100,'| cmp',(v.get('compare_at_price') or 0)/100,'| avail',v['available'],'| sku',v.get('sku'))
        except Exception as e:
            print('##',h,'status',st,'not json',body[:150].replace('\n',' '))
finally:
    t.close()
