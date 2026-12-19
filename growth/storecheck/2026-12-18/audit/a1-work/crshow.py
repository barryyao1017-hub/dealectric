import json,glob,re,sys
offers={p['id']:p for p in json.load(open('offers.json'))['products']}
urls=json.load(open('cb_urls.json'))
def lines(t): return [l.strip() for l in t.split('\n') if l.strip()]
for u,slugs in urls.items():
    if 'creality' not in u: continue
    f='render/cb_'+slugs[0]+'.json'
    try: r=json.load(open(f))
    except Exception: print('MISSING',slugs); continue
    L=lines(r['text'])
    try: i=next(k for k,l in enumerate(L) if re.match(r'^\$[\d,]+',l))
    except StopIteration: print('NO PRICE',slugs,r['href'],' / '.join(L[:12])[:200]); continue
    try: j=next(k for k,l in enumerate(L) if k>i and re.match(r'^(Add To Cart|Buy Now|Notify Me|Sold Out|Pre-?order.*)$',l,re.I))
    except StopIteration: j=i+60
    head=' / '.join(L[max(0,i-5):i+3])[:170]
    # options: pairs name/price until Accessories
    seg=L[i:j+12]
    try: a=seg.index('Options')
    except ValueError: a=0
    try: b=seg.index('Accessories')
    except ValueError: b=min(len(seg),a+40)
    opts=' / '.join(seg[a:b])[:520]
    ship=[l for k,l in enumerate(L) if re.search(r'(Estimated Shipping|Pre-?order|pre-?sale|Sold Out|Notify|In Stock|Out of Stock|Coming Soon)',l,re.I) and len(l)<120]
    sd=''
    for k,l in enumerate(L):
        if 'Estimated Shipping' in l: sd=' '.join(L[k:k+2])
    print('==',r['read_utc'],'|',' ; '.join('%s $%s'%(s,offers[s]['offer']['price']) for s in slugs))
    print('   HEAD:',head); print('   OPTS:',opts); print('   SHIP:',sd,'|',' | '.join(dict.fromkeys(ship))[:200])
