import json,glob,re,sys
offers={p['id']:p for p in json.load(open('offers.json'))['products']}
urls=json.load(open('cb_urls.json')) if __import__('os').path.exists('cb_urls.json') else {}
def lines(t): return [l.strip() for l in t.split('\n') if l.strip()]
for f in sorted(glob.glob('render/cb_*.json')):
    if sys.argv[1:] and not any(a in f for a in sys.argv[1:]): continue
    r=json.load(open(f)); L=lines(r['text']); key=f[10:-5]
    slugs=[s for u,ss in urls.items() for s in ss if u==r['url']] or [key]
    print('==',r['read_utc'],r['href'][:110]); 
    for s in slugs: print('   page:',s,offers[s]['offer']['price'],'|',offers[s].get('model'))
    # find first price line
    try: i=next(k for k,l in enumerate(L) if re.match(r'^\$[\d,]+',l))
    except StopIteration: print('   NO PRICE; head:',' / '.join(L[:25])[:400]); continue
    try: j=next(k for k,l in enumerate(L) if k>i and re.match(r'^(Add To Cart|Add to Cart|Buy Now|Notify Me|Sold Out|Pre-?order.*|Out of Stock)$',l,re.I))
    except StopIteration: j=i+40
    seg=L[max(0,i-4):min(j+8,i+90)]
    print('   '+' / '.join(seg)[:1500])
    ship=[l for l in L if re.search(r'(Estimated Shipping|ship|Ship|Pre-?order|pre-?order|Dec \d|Jan \d|January|December|stock|Stock|Sold Out)',l) and len(l)<160]
    print('   SHIP: '+' | '.join(dict.fromkeys(ship))[:700])
