import render as R,json,re,sys
def run(items,pat=r'(pre-?order|dispatch|ships?\b|shipping|deliver|in stock|sold out|out of stock|unavailable|notify|backorder|\$\d)',maxl=28,wait=11,width=150):
    for key,url in items:
        try: r=R.render(url,wait,key=key)
        except Exception as e: print('ERR',key,e); continue
        L=[l.strip() for l in r['text'].split('\n') if l.strip()]
        print('==',key,r['read_utc'],r['href'][:120],'|',r['title'][:70])
        seen=set();n=0
        for i,l in enumerate(L):
            if re.search(pat,l,re.I) and len(l)<400:
                k=l[:60]
                if k in seen: continue
                seen.add(k); print('   ',i,l[:width]); n+=1
                if n>=maxl: break
if __name__=='__main__':
    pass
