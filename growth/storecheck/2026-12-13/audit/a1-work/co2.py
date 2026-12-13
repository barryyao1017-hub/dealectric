import sys,time,json,datetime,re,os
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
for url in sys.argv[1:]:
    ctx=C.new_context()
    try:
        t=C.Tab(url,context=ctx); time.sleep(6)
        for _ in range(10):
            tx=t.eval("document.body.innerText")
            if "Subtotal" in tx: break
            time.sleep(3)
        href=t.eval('location.href'); tx=t.eval('document.body.innerText')
        t.close()
    finally:
        C.dispose_context(ctx)
    utc=datetime.datetime.now(datetime.UTC).strftime('%H:%M')
    print('=====',utc,url,'\n -> ',href[:120])
    i=tx.find('Cost summary')
    if i<0: i=tx.find('Subtotal')
    print('   len',len(tx),tx[max(0,i-250):i+450].replace('\n',' | '))
