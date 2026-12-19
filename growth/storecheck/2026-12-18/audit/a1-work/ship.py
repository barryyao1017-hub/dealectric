import json,sys,re,glob
pat=re.compile(r'(pre[- ]?order|pre[- ]?sale|presale|backorder|ETA|expected to|estimated to|ship[a-z]* (on|by|around|from|before|after|approximately|within|in|out)[^.]{0,60}(Jan|Feb|Mar|Dec|week|month|day)|(Jan|Feb|Dec)[a-z]*\.? ?\d{1,2})',re.I)
def go(slug,n=4,w=230):
    r=json.load(open('shop/'+slug+'.json'))
    out=[];seen=set()
    for s in (r.get('snips') or [])+(r.get('snips_script') or []):
        m=pat.search(s)
        if m:
            a=max(0,m.start()-90); x=s[a:a+w]
            k=s[m.start():m.start()+40]
            if k in seen: continue
            seen.add(k); out.append(x)
    print('==',slug,r.get('read_utc'),'|',(r.get('title') or '')[:50])
    for x in out[:n]: print('    ~',x)
for a in sys.argv[1:]:
    if '*' in a:
        for f in sorted(glob.glob('shop/'+a+'.json')): go(f[5:-5])
    else: go(a)
