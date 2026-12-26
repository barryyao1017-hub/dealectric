from rd2 import *
ctx=C.new_context()
CL="((s)=>{const e=[...document.querySelectorAll('button,label,[role=radio],a,div[role=button]')].filter(x=>(x.innerText||'').trim().startsWith(s)&&x.offsetParent);if(e.length){e[0].click();return e.length+' '+e[0].innerText.slice(0,200).replace(/\\n/g,' / ')}return 'none: '+[...document.querySelectorAll('button,label,[role=radio]')].map(x=>(x.innerText||x.getAttribute('aria-label')||'').slice(0,60).replace(/\\n/g,'/')).join(' ; ')})(%s)"
try:
    t=C.Tab('https://wooting.io/configurator/wooting-80he',ctx); time.sleep(12)
    print(safe(t,"[...document.querySelectorAll('button,label,[role=radio]')].map(x=>(x.innerText||x.getAttribute('aria-label')||'').slice(0,120).replace(/\\n/g,'/')+(x.disabled?' [disabled]':'')).join('\\n')"))
    for s in ['Pre-assembled','Next step','ANSI','Next step','Zinc','Next step']:
        print('>>',s,safe(t,CL%json.dumps(s))); time.sleep(4); print(re.sub(r'\n\s*\n+','\n',safe(t,'document.body.innerText') or '')[:1300]); print('---')
    open('woot.png','wb').write(base64.b64decode(t.call('Page.captureScreenshot',format='png')['data']))
    t.close()
finally: C.dispose_context(ctx)
