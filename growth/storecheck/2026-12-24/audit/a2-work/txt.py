import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.o=[]; s.skip=0; s.h=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style'): s.skip+=1
        if t in('p','div','tr','h1','h2','h3','li','section','table','br','dt','dd','ul'): s.o.append('\n')
        if t in('td','th'): s.o.append(' | ')
        if t=='a': s.h.append(a.get('href','')); s.o.append('[')
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
        if t=='a': s.o.append(']('+(s.h.pop() if s.h else '')+')')
    def handle_data(s,d):
        if not s.skip: s.o.append(re.sub(r'\s+',' ',d))
p=P(); p.feed(open(sys.argv[1]).read()); print(re.sub(r'\n\s*\n+','\n',''.join(p.o)))
