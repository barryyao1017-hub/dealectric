import json,re,hashlib,html,os,sys
from vis import visible
def key(u): return hashlib.md5(u.encode()).hexdigest()[:12]
def unesc(s):
    try: s=json.loads('"'+s+'"')
    except Exception: pass
    try: s=json.loads('"'+s+'"') if '\\u003c' in s else s
    except Exception: pass
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
def load(u):
    k=key(u); out={'url':u,'key':k}
    try: out['js']=json.load(open(f'store/{k}.js'))
    except Exception as e: out['js']=None; out['jserr']=str(e)[:100]
    try: h=open(f'store/{k}.html').read()
    except Exception: h=''
    out['html']=h
    return out
SHIP=re.compile(r'(pre-?order|pre-?sale|ship|sold out|out of stock|coming soon|notify|deliver|dispatch|available)',re.I)
def notices(h):
    L=visible(h)
    res=[]
    for l in L:
        if SHIP.search(l) and len(l)<260: res.append(l)
    # dedupe keep order
    seen=set(); out=[]
    for l in res:
        if l not in seen: seen.add(l); out.append(l)
    return out
def variant_notes(h,vid):
    """strings in the serialized data right before ',<vid>,' (the option's description)"""
    res=[]
    for m in re.finditer(r'\\"((?:[^"\\]|\\\\.|\\[^"])*?)\\",%d,'%vid,h):
        s=m.group(1)
        if 'CommentEditorTheme' in s or 'ship' in s.lower():
            res.append(unesc(s.replace('\\\\','\\')))
    return list(dict.fromkeys(res))
if __name__=='__main__':
    o=load(sys.argv[1]); print(o['js'] and [(v['id'],v['title'],v['price'],v['available']) for v in o['js']['variants']])
    for n in notices(o['html']): print(' N:',n)
    if o['js']:
        for v in o['js']['variants']: print(' V:',v['id'],variant_notes(o['html'],v['id']))
