import re,html,sys
def visible(h):
    h=re.sub(r'<script\b.*?</script>',' ',h,flags=re.S|re.I)
    h=re.sub(r'<style\b.*?</style>',' ',h,flags=re.S|re.I)
    h=re.sub(r'<svg\b.*?</svg>',' ',h,flags=re.S|re.I)
    h=re.sub(r'<(br|/p|/div|/li|/h\d|/tr|/span|/button|/a)[^>]*>','\n',h,flags=re.I)
    t=html.unescape(re.sub(r'<[^>]+>','',h))
    lines=[re.sub(r'\s+',' ',l).strip() for l in t.split('\n')]
    return [l for l in lines if l]
if __name__=='__main__':
    L=visible(open(sys.argv[1]).read())
    print(len(L))
    for i,l in enumerate(L[:int(sys.argv[2]) if len(sys.argv)>2 else 200]): print(i,l[:200])
