import cart,json,glob,os,re,time
codes=json.load(open('ugreen_codes.json'))
offers={p['id']:p for p in json.load(open('offers.json'))['products']}
def vid(slug):
    r=json.load(open('shop/'+slug+'.json')); vs=r['variants']
    want=r.get('cartvar') or r.get('variant')
    for v in vs:
        if want and str(v['id'])==str(want): return v
    return vs[0]
res={}
if os.path.exists('xmas.json'): res=json.load(open('xmas.json'))
def run(host,slug,code,key):
    if key in res: return
    v=vid(slug)
    if not v['available']: res[key]={'skip':'unavailable'}; return
    try:
        r=cart.test(host,v['id'],code,wait=22,label='x_'+key)
        t=r['text']
        m=re.search(r'Order discount\s*\n?\s*[−-]\s*\$([\d.,]+)',t) or re.search(re.escape(code)+r'\s*\(-\$([\d.,]+)\)',t,re.I)
        sub=re.search(r'Subtotal\s*\n?\s*\$([\d.,]+)',t)
        res[key]={'slug':slug,'code':code,'off':m.group(1) if m else None,'subtotal':sub.group(1) if sub else None,'read_utc':r['read_utc'],'len':len(t)}
    except Exception as e: res[key]={'err':str(e)}
    json.dump(res,open('xmas.json','w'),indent=1)
# rejected-code retests
for slug,code in [('ugreen-nexode-25000mah-200w-power-bank','UL35525'),('ugreen-thunderbolt-5-nvme-enclosure-with-fan','UL45789'),('ugreen-nexode-pro-160w-5-port','UL65636'),('ugreen-magflow-pro-qi2-25w-car-charger-cooling','UL75250'),('ugreen-nexode-65w-travel-charger-us-uk-eu','UL90409'),('ugreen-nexode-500w-6-port-desktop-charger','BFCM26')]:
    run('us.ugreen.com',slug,code,'rej_'+code)
# 26XMAS on every us.ugreen.com no-code in-stock row without a printed product code
for f in sorted(glob.glob('shop/ugreen-*.json')):
    r=json.load(open(f)); s=r['slug']
    if r.get('js_status')!=200: continue
    o=offers[s]['offer']
    if o.get('coupon'): continue
    host=r['host']
    if host=='us.ugreen.com':
        pc=[c for c in codes.get(s,{}).get('codes',[]) if '26XMAS' not in c]
        if pc: continue
    run(host,s,'26XMAS','x_'+s)
print('done',len(res))
