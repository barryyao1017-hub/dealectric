from rd import *
import re,base64
TXT="(()=>{if(!document.body)return '';const c=document.body.cloneNode(true);c.querySelectorAll('script,style,svg,noscript,option').forEach(e=>e.remove());return [...c.querySelectorAll('*')].filter(e=>!e.children.length&&e.textContent.trim()).map(e=>e.textContent.trim()).join(' | ')})()"
def safe(t,j):
    try: return t.eval(j)
    except Exception as e: return ''
def checkout(url,maxw=60):
    ctx=C.new_context()
    try:
        t=C.Tab(url,ctx); x=''; e=time.monotonic()+maxw
        while time.monotonic()<e:
            time.sleep(4); x=safe(t,TXT) or ''
            if 'Total' in x and 'Order summary' in x: time.sleep(3); x=safe(t,TXT); break
        i=x.find('Order summary'); h=safe(t,'location.href'); t.close()
        print('## CO',url,now(),h[:90]); print('   ',x[i:i+1500] if i>=0 else x[:1500])
    finally: C.dispose_context(ctx)
def page(url,ctx=None,maxw=40,settle=5,js=None,shot=None,minlen=800):
    t=C.Tab(url,ctx)
    try:
        e=time.monotonic()+maxw; x=''
        while time.monotonic()<e:
            time.sleep(3); x=safe(t,"document.body?document.body.innerText:''") or ''
            if len(x)>minlen: break
        time.sleep(settle); x=safe(t,"document.body?document.body.innerText:''") or ''
        r={'t':now(),'url':safe(t,'location.href'),'title':safe(t,'document.title'),'text':re.sub(r'\n\s*\n+','\n',x)}
        if js: r['js']=safe(t,js)
        if shot: open(shot,'wb').write(base64.b64decode(t.call('Page.captureScreenshot',format='png')['data']))
        return r
    finally: t.close()
