import json,re,hashlib,urllib.parse as U,os
from decimal import Decimal as Dc
D=json.load(open('go_decoded.json')); R=json.load(open('bf_rows.json'))
BL={x['slug']:x for x in json.load(open('bl_rows.json'))}
AP=json.load(open('ap_variants.json')); Q4=json.load(open('q4_res.json'))
NL={o['link']:o for o in json.load(open('namelinks.json'))}
def key(u): return hashlib.md5(u.encode()).hexdigest()[:12]
def money(s): return Dc(re.match(r'\$([\d,.]+)',s).group(1).replace(',',''))
def fm(x): return '${:,.2f}'.format(x)
# ---------- ALLPOWERS store status
def ap_status(slug):
    mu=D[slug]['merchant_url']; o=json.load(open(f'chrome/{key(mu)}.json')); t=o['text']
    L=[l.strip() for l in t.split('\n') if l.strip()]
    vt=AP[slug]['vtitle']
    a=next((i for i,l in enumerate(L) if l in ('Model','Model selection','Your Selection','Bundle','Color')),None)
    b=next((i for i,l in enumerate(L) if l=='Recommended Add-ons'),len(L))
    seg=L[a+1:b] if a is not None else L[:b]
    # find the block of this variant: line equal to variant title (or product title for Default Title)
    names=[i for i,l in enumerate(seg) if not l.startswith(('$','Save $')) and l not in ('PRE-ORDER',"WHAT'S INCLUDED") and 'dispatch' not in l.lower() and not re.match(r'^\d ×',l)]
    idx=None
    for i in names:
        if seg[i].replace(' ','').lower()==vt.replace(' ','').lower(): idx=i
    if idx is None:
        idx=names[0] if names else 0
    # block until next option name that is followed by price/PRE-ORDER
    blk=[]
    for j in range(idx+1,len(seg)):
        l=seg[j]
        if l=="WHAT'S INCLUDED": break
        if j in names and j+1<len(seg) and (seg[j+1].startswith('$') or seg[j+1]=='PRE-ORDER'): break
        blk.append(l)
    pre='PRE-ORDER' in blk; disp=next((l for l in blk if 'dispatch' in l.lower()),None)
    head=L[:a] if a is not None else L[:40]
    sold=('Sold out' in head) or not AP[slug]['avail']
    return {'pre':pre,'disp':disp,'sold':sold,'utc':o['utc'],'name':seg[idx] if seg else ''}
MON={'Jan':1,'Feb':2,'Mar':3,'Apr':4,'May':5,'Jun':6,'Jul':7,'Aug':8,'Sep':9,'Oct':10,'Nov':11,'Dec':12}
def parse_claim_stock(p):
    m=re.match(r'\$[\d,.]+\s*(?:\((.*)\))?\s*//',p); s=(m.group(1) or '') if m else ''
    return s
rows=[]
for r in R:
    slug=r['buy'][0].rsplit('/',1)[1]; brand=r['name'].split()[0]
    row={'slug':slug,'name':r['name'],'brand':brand,'claim_price':money(r['price']),'claim_stock':parse_claim_stock(r['price']),'code':r['code'],'after':money(r['after']),'r':r}
    rows.append(row)
json.dump([{k:(str(v) if isinstance(v,Dc) else v) for k,v in x.items() if k!='r'} for x in rows],open('bf_parsed.json','w'),indent=1)
if __name__=='__main__':
    for x in rows:
        if x['brand']!='ALLPOWERS': continue
        s=ap_status(x['slug']); q=Q4.get('co_ap_'+x['slug'],{})
        print(f"{x['slug']:45s} | claim: {x['claim_stock'] or '-':70s} | store: pre={s['pre']} disp={s['disp']} sold={s['sold']} | checkout: {'SOLD OUT' if q.get('soldout') else q.get('total')} | blockname={s['name']}")
