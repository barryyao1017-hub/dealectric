import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style'): s.skip+=1
        if t=='a': s.out.append('[')
        if t in('p','h1','h2','h3','li','tr','div','br','table','ul','ol'): s.out.append('\n')
        if t in('td','th'): s.out.append(' | ')
        s._href=a.get('href') if t=='a' else getattr(s,'_href',None)
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
        if t=='a': s.out.append(']('+str(s._href)+')')
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
p=P(); p.feed(open(sys.argv[1]).read())
t=''.join(p.out); t=re.sub(r'\n\s*\n+','\n',t)
print(t)
