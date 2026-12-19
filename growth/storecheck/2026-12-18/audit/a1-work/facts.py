import json,glob,os,re
W=os.path.dirname(os.path.abspath(__file__))
offers={p['id']:p for p in json.load(open(W+'/offers.json'))['products']}
go=json.load(open(W+'/golinks.json'))
cb_urls=json.load(open(W+'/cb_urls.json'))
cb_key={s:'cb_'+ss[0] for u,ss in cb_urls.items() for s in ss}
bv=json.load(open(W+'/bambu_variants.json'))
BV={'bambu-lab-a1':'A1','bambu-lab-a1-mini-combo':'A1 mini Combo','bambu-lab-h2d':'H2D','bambu-lab-h2s':'H2S','bambu-lab-p2s':'P2S','bambu-lab-p2s-2':'P2S','bambu-lab-p2s-3':'P2S','bambu-lab-x2d':'X2D','bambu-lab-x2d-2':'X2D'}
def money(x): 
    s=f"{x:,.2f}"; return '$'+(s[:-3] if s.endswith('.00') else s)
def fact(slug):
    """returns dict price, avail, read, how, url, title"""
    o=offers[slug]['offer']; mu=o['merchant_url']
    f=W+'/shop/'+slug+'.json'
    if os.path.exists(f):
        r=json.load(open(f)); vs=r.get('variants') or []
        want=r.get('cartvar') or r.get('variant'); sel=[v for v in vs if want and str(v['id'])==str(want)]
        if not sel and vs:
            # pick the variant whose price equals page price, else first
            sel=[v for v in vs if abs(v['price']/100-o['price'])<0.005][:1] or vs[:1]
        if sel:
            v=sel[0]; return dict(price=v['price']/100,avail=v['available'],read=r['read_utc'],how='store product data (.js), US/USD view',url=mu,title=r.get('title'),variant=v['title'])
        return dict(price=None,avail=None,read=r.get('read_utc'),how='product data not found (HTTP %s)'%r.get('js_status'),url=mu,title=None,variant=None)
    k=cb_key.get(slug)
    if k and os.path.exists(W+'/render/'+k+'.json'):
        r=json.load(open(W+'/render/'+k+'.json'))
        read=r['read_utc']
        if slug in BV: read=bv[BV[slug]]['read_utc']
        return dict(price=o['price'],avail=o.get('in_stock'),read=read,how='rendered store page',url=mu,title=r['title'],variant=offers[slug].get('model'))
    return dict(price=None,avail=None,read=None,how='not read',url=mu,title=None,variant=None)
