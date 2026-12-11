#!/usr/bin/env python3.12
"""rd.py URL [--wait N] [--max N] [--grep REGEX] [--js EXPR] [--save NAME]: open URL in a background tab of the agent's Chrome, print text, close."""
import sys,time,re,argparse,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
ap=argparse.ArgumentParser(); ap.add_argument('url'); ap.add_argument('--wait',type=float,default=8); ap.add_argument('--max',type=int,default=3000)
ap.add_argument('--grep'); ap.add_argument('--js',action='append'); ap.add_argument('--save'); ap.add_argument('--ctx',type=int,default=0)
a=ap.parse_args()
t=C.Tab(a.url)
try:
    time.sleep(a.wait)
    print('READ_UTC',datetime.datetime.utcnow().strftime('%H:%M'))
    print('HREF',t.eval("location.href")); print('TITLE',t.eval("document.title"))
    txt=t.eval("document.body?document.body.innerText:''") or ''
    if a.save: open(a.save,'w').write(txt)
    if a.grep:
        lines=txt.split('\n'); rx=re.compile(a.grep,re.I); seen=set()
        for i,l in enumerate(lines):
            if rx.search(l):
                for j in range(max(0,i-a.ctx),min(len(lines),i+a.ctx+1)):
                    if j not in seen and lines[j].strip(): seen.add(j); print(f'{j}: {lines[j].strip()[:300]}')
    else:
        print(re.sub(r'\n\s*\n+','\n',txt)[:a.max])
    for js in a.js or []:
        try: print('JS>',t.eval(js))
        except Exception as e: print('JSERR',e)
finally:
    t.close()
