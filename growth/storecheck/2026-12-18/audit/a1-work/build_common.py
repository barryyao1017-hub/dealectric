import json,re,os,glob,html
from facts import *
CL={}   # page -> list of claims
FI=[]   # findings
PICK={}
def C(page,claim,where,store,verdict):
    CL.setdefault(page,[]).append(dict(claim=claim,where=where,store=store,verdict=verdict))
def F(page,verdict,where,quote,store,read_utc,fix):
    FI.append(dict(page=page,verdict=verdict,where=where,quote=quote,store=store,read_utc=read_utc,fix=fix))
def X(page,verdict,claim,where,quote,store,read_utc,fix):
    C(page,claim,where,store+' (read %s UTC)'%read_utc,{'inconsistent':'internally inconsistent','cnv':'could not verify'}.get(verdict,verdict)); F(page,verdict,where,quote,store,read_utc,fix)
def cartrec(label):
    fs=glob.glob(W+'/cart/'+label+'_*.json')
    return json.load(open(fs[0])) if fs else None
def rows_of(page,tindex=0):
    h=open(W+'/'+page+'.html').read()
    tb=re.findall(r'<table[\s\S]*?</table>',h)[tindex]
    out=[]
    for tr in re.findall(r'<tr[\s\S]*?</tr>',tb)[1:]:
        cells=[html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]*>',' ',c))).strip() for c in re.findall(r'<t[dh][^>]*>([\s\S]*?)</t[dh]>',tr)]
        gm=re.search(r'dealectric\.com/go/([a-z0-9\-]+)',tr); am=re.search(r'amazon\.com/dp/(\w+)',tr); im=re.search(r'<a href="/([a-z0-9\-]+)"',tr)
        out.append(dict(cells=cells,go=gm.group(1) if gm else None,asin=am.group(1) if am else None,internal=im.group(1) if im else None,raw=tr))
    return out
def golink_ok(slug):
    v=go[slug]
    return v['code']=='302'
