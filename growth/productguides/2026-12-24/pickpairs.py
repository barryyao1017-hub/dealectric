import sys,json,collections,re,html,os,itertools,random,statistics as st
W='/private/tmp/claude-501/s/423238911808/scratchpad/wt5'; os.chdir(W)
sys.path.insert(0,'src'); sys.path.insert(0,'growth/evals')
import products as P, storedcopy as S
FIRST_BY=sys.argv[1] if len(sys.argv)>1 else '2026-11-22'
ALLOW_SOLDOUT='soldout' in sys.argv
rows=[json.loads(l) for l in open('/Users/jiayiyao/Desktop/dealectric/growth/focus/crawls/fetches.jsonl')]
pc=S.page_crawls(rows)
t=[json.loads(l) for l in open('growth/learnings/trend.jsonl')]
sold=set()
for d in t:
    for s in d.get('sales') or []:
        if s.get('product'): sold.add(s['product'])
        for c in s.get('candidates') or []: sold.add(c)
D='growth/productguides/2026-12-22/'
excl=set("bluetti-ac180-200w-solar-kit qidi-plus5 glinet-beryl-ax-gl-mt3000 3dmakerpro-mole-3d-scanner gardepro-e5-2-0-non-cellular enabot-ebo-air-2-plus evdance-level-2-nema-10-30-24a-j1772 bluetti-elite-100-mini qidi-q2 evdance-level-2-nema-14-30-24a-j1772 enabot-ebo-air-2".split())
for f in ('pairs.json','pairs-wave2.json'):
    for r in json.load(open(D+f))['pairs']: excl|={r['guide'],r['control']}
KIT=re.compile(r'solar-kit|bundle|-kit$|2-pack|charger-\d|-b\d00k|trolley|hub-|-amazon$')
THIN={'cable','phone-case','lens-filter','phone-wallet','travel-adapter','camera-accessory','smart-plug'}
def oaidays(s,since): return len({x[:10] for x in pc.get('/'+s,{}).get('OAI-SearchBot',[]) if x>=since})
def cu(s,since): return len([x for x in pc.get('/'+s,{}).get('ChatGPT-User',[]) if x>=since])
def first(s):
    ts=[x for v in pc.get('/'+s,{}).values() for x in v]; return min(ts)[:10] if ts else None
def words(s):
    h=open(f'docs/{s}.html').read(); m=re.search(r'(?s)<main.*?</main>',h); h=m.group(0) if m else h
    return len(html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>","",h))).split())
cand=[]; seen=set(); why=collections.Counter()
for p in P.PRODUCTS:
    s=p['slug']
    if not os.path.exists(f'docs/{s}.html') or s in excl or p.get('guide'): continue
    if s in sold: why['sold']+=1; continue
    if KIT.search(s): why['kit']+=1; continue
    if p['category'] in THIN: why['thin']+=1; continue
    if p.get('in_stock') is False and not ALLOW_SOLDOUT: why['soldout']+=1; continue
    if oaidays(s,'2026-11-24')>1: why['fresh']+=1; continue
    f=first(s)
    if not f or f>FIRST_BY: why['new']+=1; continue
    if (p['brand'],p['model']) in seen: continue
    seen.add((p['brand'],p['model']))
    cand.append(dict(slug=s,cat=p['category'],brand=p['brand'],amz=p['program'].startswith('amazon'),oai_all=oaidays(s,'2026-01-01'),cu30=cu(s,'2026-11-24'),words=words(s),first=f,instock=p.get('in_stock') is not False))
bycat=collections.defaultdict(list)
for c in cand: bycat[c['cat']].append(c)
def cost(a,b): return abs(a['cu30']-b['cu30'])*100+abs(a['words']-b['words'])+abs(a['oai_all']-b['oai_all'])*200+abs((a['first']>'2026-11-22')-(b['first']>'2026-11-22'))*300+(a['instock']!=b['instock'])*1000
best=[]
for cat,L in bycat.items():
    used=set(); ps=[]
    for k,a,b in sorted([(cost(a,b),a,b) for a,b in itertools.combinations(L,2) if a['amz']==b['amz'] and abs(a['cu30']-b['cu30'])<=2 and a['instock']==b['instock'] and (a['first']>'2026-11-22')==(b['first']>'2026-11-22')],key=lambda x:x[0]):
        if a['slug'] in used or b['slug'] in used: continue
        used|={a['slug'],b['slug']}; ps.append((k,a,b))
    best.append((cat,ps))
print('why',dict(why),'pool',len(cand),'pairs available',sum(len(p) for c,p in best))
if 'write' in sys.argv:
    chosen=[]; rnd=0
    while len(chosen)<100 and rnd<20:
        for cat,ps in sorted(best,key=lambda x:-len(x[1])):
            if rnd<len(ps) and len(chosen)<100: chosen.append((cat,)+ps[rnd][1:])
        rnd+=1
    R=random.Random(20261224); out=[]
    for cat,a,b in chosen:
        g,c=(a,b) if R.random()<0.5 else (b,a)
        out.append({'cat':cat,'guide':g['slug'],'control':c['slug'],'words':[g['words'],c['words']],'amz':a['amz'],'cu30':[g['cu30'],c['cu30']],'oai_ever':[g['oai_all'],c['oai_all']],'first':[g['first'],c['first']],'in_stock':a['instock'],'brands':[g['brand'],c['brand']]})
    print(len(out), 'max per cat', collections.Counter(r['cat'] for r in out).most_common(3))
    for i,n in ((0,'G'),(1,'C')): print(n,'median words',st.median(r['words'][i] for r in out),'sum cu30',sum(r['cu30'][i] for r in out),'oai2',sum(r['oai_ever'][i]>1 for r in out),'new pages',sum(r['first'][i]>'2026-11-22' for r in out))
    print('amz pairs',sum(r['amz'] for r in out),'sold-out pairs',sum(not r['in_stock'] for r in out))
    json.dump({'seed':20261224,'made':'2026-12-24','wave':3,'first_crawled_by':FIRST_BY,'soldout_allowed':ALLOW_SOLDOUT,'pairs':out},open('/private/tmp/claude-501/s/423238911808/scratchpad/guides300/pairs-wave3.json','w'),indent=1)
