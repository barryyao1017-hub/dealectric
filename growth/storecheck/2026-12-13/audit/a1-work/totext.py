import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style'): s.skip+=1
        if t=='a':
            h=dict(a).get('href','')
            s.out.append('[A href=%s]'%h)
        if t in('p','tr','li','h1','h2','h3','div','br','table','section'): s.out.append('\n')
        if t in('td','th'): s.out.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
        if t=='a': s.out.append('[/A]')
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
p=P(); p.feed(open(sys.argv[1]).read())
t=''.join(p.out); t=re.sub(r'\n\s*\n+','\n',t); print(t)
