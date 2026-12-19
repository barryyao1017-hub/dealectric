import json,sys,glob,os
offers={p['id']:p for p in json.load(open('offers.json'))['products']}
def show(slug,snips=8):
    r=json.load(open('shop/'+slug+'.json')); o=offers.get(slug,{}).get('offer',{})
    print('==',slug,'| offer price',o.get('price'),'in_stock',o.get('in_stock'),'| read',r.get('read_utc'),'|',r.get('title'),'| js',r.get('js_status'),r.get('currency'),r.get('country'))
    want=r.get('cartvar') or r.get('variant')
    vs=r.get('variants') or []
    for v in vs:
        mark='*' if want and str(v['id'])==str(want) else ' '
        if len(vs)<=8 or mark=='*' : print('  ',mark,v['id'],v['title'][:60],v['price']/100,'cmp',(v['cmp'] or 0)/100,'avail',v['available'],v['sku'])
    if want and not any(str(v['id'])==str(want) for v in vs): print('   !! wanted variant',want,'NOT in product')
    for s in (r.get('snips') or [])[:snips]: print('     ~',s[:260])
    for s in (r.get('snips_script') or [])[:4]: print('     #',s[:220])
if __name__=='__main__':
    n=int(os.environ.get('SN','8'))
    for s in sys.argv[1:]: show(s,n)
