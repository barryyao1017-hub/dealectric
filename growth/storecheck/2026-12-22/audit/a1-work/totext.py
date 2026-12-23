import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('script','style'): s.skip+=1
        if t=='a' and a.get('href'): s.out.append('[')
        if t in('p','tr','li','h1','h2','h3','div','br','section','table'): s.out.append('\n')
        if t in('td','th'): s.out.append(' | ')
        s.cur=a
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
        if t=='a': s.out.append('](%s)'%getattr(s,'lasthref','') )
    def handle_starttag2(s): pass
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
p=P()
src=open(sys.argv[1]).read()
# simpler: replace anchors with markdown
src=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',lambda m:'['+re.sub('<[^>]+>','',m.group(2))+']('+m.group(1)+')',src,flags=re.S)
src=re.sub(r'<(script|style)[^>]*>.*?</\1>','',src,flags=re.S)
src=re.sub(r'<(td|th)[^>]*>',' | ',src)
src=re.sub(r'<(p|tr|li|h\d|div|br|section|table|ul|ol)[^>]*>','\n',src)
src=re.sub(r'<[^>]+>','',src)
src=html.unescape(src)
src=re.sub(r'[ \t]+',' ',src); src=re.sub(r'\n\s*\n+','\n',src)
print(src)
