import json,re,glob
def blocks(text):
    L=[l.strip() for l in text.split('\n') if l.strip()]
    try: i=L.index('Model')
    except ValueError:
        return None,L
    out=[]; j=i+1; cur=None
    while j<len(L) and L[j] not in ('Recommended Add-ons','Quantity:','Add to cart','Sold out','Notify me when available'):
        l=L[j]
        if l=="WHAT'S INCLUDED":
            if cur: cur['selected']=True
            j+=1
            while j<len(L) and (L[j].startswith(('1 ×','2 ×','3 ×','4 ×','1×','2×')) or re.match(r'^[A-Z0-9][A-Za-z0-9 ]{0,12}$',L[j]) and not L[j+1].startswith('$') and L[j+1]!='PRE-ORDER' and 'OUT' not in L[j+1].upper()):
                j+=1
            continue
        if l.startswith('$') and cur is not None:
            cur.setdefault('prices',[]).append(l)
        elif l.startswith('Save $') and cur is not None: cur['save']=l
        elif l in ('PRE-ORDER','SOLD OUT','Sold out','OUT OF STOCK') and cur is not None: cur.setdefault('tags',[]).append(l)
        elif 'dispatch' in l.lower() and cur is not None: cur['dispatch']=l
        else:
            cur={'name':l}; out.append(cur)
        j+=1
    tail=L[j:j+40]
    return out,tail
if __name__=='__main__':
    K=json.load(open('chrome_keys.json'))
    for f in sorted(glob.glob('chrome/*.json')):
        o=json.load(open(f)); k=f.split('/')[-1][:-5]
        if 'iallpowers' not in o.get('url',''): continue
        b,tail=blocks(o.get('text',''))
        print('#####',K[k]['slugs'],o.get('href','')[-60:],o.get('utc'))
        if b is None:
            t=o['text']; i=t.find('Zoom'); print('   NO MODEL BLOCK:',t[i:i+700].replace('\n',' | '))
        else:
            for x in b: print('   ',('*' if x.get('selected') else ' '),x['name'],'|',x.get('tags'),'|',x.get('prices'),'|',x.get('dispatch'))
            btn=[l for l in tail if l in ('Add to cart','Sold out','Notify me when available','Pre-order','Pre-Order')]
            print('    button:',btn[:3])
