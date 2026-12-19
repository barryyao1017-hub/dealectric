import rd,json,time,sys
JS=r"""(async()=>{try{const r=await fetch(%s,{credentials:'include'});const st=r.status;const u=r.url;let j=null;try{j=await r.json()}catch(e){};return JSON.stringify({st:st,u:u,j:j})}catch(e){return JSON.stringify({err:String(e)})}})()"""
def read(host,paths,maxv=8,save=None):
    t=rd.tab('https://'+host+'/cart.js',5); out={}
    try:
        for p in paths:
            r=json.loads(t.eval(JS%json.dumps(p))); out[p]=r; r['read_utc']=rd.now()
            j=r.get('j')
            if j and 'variants' in j:
                print('==',host,p,r['st'],rd.now(),'|',j.get('title','')[:70])
                for v in j['variants'][:maxv]: print('     ',v['id'],v['title'][:50],v['price']/100,'cmp',(v.get('compare_at_price') or 0)/100,'avail',v['available'])
            elif j and 'resources' in j:
                print('==',host,p,r['st']); 
                for x in j['resources']['results'].get('products',[])[:8]: print('     ',x.get('handle'),'|',x.get('title')[:60],'|',x.get('price'),x.get('available'))
            else: print('==',host,p,r.get('st'),r.get('u'),str(j)[:120],r.get('err'))
            time.sleep(1.2)
    finally: t.close()
    if save: json.dump(out,open(save,'w'))
    return out
