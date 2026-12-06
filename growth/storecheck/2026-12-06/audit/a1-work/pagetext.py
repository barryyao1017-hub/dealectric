import sys,re,subprocess,html
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
def fetch(u,out=None):
    r=subprocess.run(['curl','-sL','--compressed','-A',UA,'-H','Accept-Language: en-US,en;q=0.9','-w','\n%{http_code} %{url_effective}',u],capture_output=True,text=True,errors='replace')
    body,_,tail=r.stdout.rpartition('\n')
    if out: open(out,'w').write(body)
    return body,tail
def text(b):
    b=re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>',' ',b)
    b=re.sub(r'(?s)<[^>]+>','\n',b); b=html.unescape(b)
    b=re.sub(r'[ \t\r]+',' ',b); b=re.sub(r'\n\s*\n+','\n',b)
    return b
if __name__=='__main__':
    u=sys.argv[1]; pat=sys.argv[2] if len(sys.argv)>2 else None
    out=sys.argv[3] if len(sys.argv)>3 else None
    b,t=fetch(u,out); print('##',t,len(b))
    tx=text(b)
    if pat:
        lines=tx.split('\n')
        for i,l in enumerate(lines):
            if re.search(pat,l,re.I): print(i,':',l.strip()[:400])
    else: print(tx[:6000])
