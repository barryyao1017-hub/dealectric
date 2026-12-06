import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0; s.href=None
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style'):
            if t=='script' and a.get('type')=='application/ld+json': s.out.append('\n[LDJSON]'); return
            s.skip+=1
        if t=='a': s.href=a.get('href'); s.out.append('[')
        if t in('p','div','li','tr','h1','h2','h3','table','br','section','ul','ol','dt','dd'): s.out.append('\n')
        if t in('td','th'): s.out.append(' | ')
        if t=='img': s.out.append('<img alt=%r>'%a.get('alt',''))
        if t=='meta' and (a.get('name')=='description' or a.get('property') in('og:title','og:description')): s.out.append('\n[META %s] %s\n'%(a.get('name') or a.get('property'),a.get('content')))
    def handle_endtag(s,t):
        if t in('script','style') and s.skip: s.skip-=1
        if t=='a': s.out.append('](%s)'%s.href); s.href=None
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
p=P(); p.feed(open(sys.argv[1]).read()); t=''.join(p.out)
t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
print(t)
