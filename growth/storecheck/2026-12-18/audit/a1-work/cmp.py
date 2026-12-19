import json,glob,os,sys
offers={p['id']:p for p in json.load(open('offers.json'))['products']}
for f in sorted(glob.glob('shop/*.json')):
    r=json.load(open(f)); s=r['slug']
    if sys.argv[1:] and not any(a in r['host'] for a in sys.argv[1:]): continue
    o=offers[s]['offer']; vs=r.get('variants') or []
    want=r.get('cartvar') or r.get('variant')
    sel=[v for v in vs if want and str(v['id'])==str(want)]
    note=''
    if not sel:
        if want: note='WANTED VARIANT MISSING '
        if len(vs)==1: sel=vs
        else: note+='multi-variant no pick(%d) '%len(vs)
    if sel:
        v=sel[0]; sp=v['price']/100
        flag='' if abs(sp-o['price'])<0.005 else '  <<< PRICE DIFF'
        aflag='' if bool(v['available'])==bool(o.get('in_stock')) else '  <<< STOCK DIFF'
        print(f"{s:55s} offer {o['price']:>8} stock {str(o.get('in_stock')):5s} | store {sp:>8} avail {str(v['available']):5s} cmp {(v['cmp'] or 0)/100:>8} [{v['title'][:28]}] {r['title'][:40]!r} {r['read_utc']} {note}{flag}{aflag}")
    else:
        print(f"{s:55s} offer {o['price']:>8} | {note} {r.get('title')!r} js={r.get('js_status')}")
        for v in vs[:12]: print('      ',v['id'],v['title'][:50],v['price']/100,v['available'])
