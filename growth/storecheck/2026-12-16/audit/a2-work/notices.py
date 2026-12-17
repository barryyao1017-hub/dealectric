import sys,time,json,datetime; sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
url=sys.argv[1]; out=sys.argv[2]; wait=float(sys.argv[3]) if len(sys.argv)>3 else 10
t=C.Tab(url); time.sleep(wait)
try:
    print(datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC'), t.eval("location.href"),'|', t.eval("document.title"))
    js = r"""
    (()=>{const out=[];
    const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
    let n; while(n=w.nextNode()){const s=n.textContent.trim(); if(/ships|shipping on|pre-?sale|pre-?order|expected|sold out|out of stock|in stock|notify me|add to cart|buy now|dispatch|back ?order/i.test(s)&&s.length<300){let e=n.parentElement;const vis=!!(e.offsetWidth||e.offsetHeight||e.getClientRects().length);out.push((vis?'VIS ':'HID ')+s+'  <'+e.tagName+'>');}}
    return out.join('\n')})()
    """
    print(t.eval(js))
    txt=t.eval("document.body.innerText"); open(out,'w').write(txt)
finally: t.close()
