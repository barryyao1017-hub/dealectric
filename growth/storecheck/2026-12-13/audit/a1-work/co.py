import sys,time,json,datetime,re
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
for url in sys.argv[1:]:
    t=C.Tab(url); time.sleep(14)
    href=t.eval('location.href'); tx=t.eval('document.body.innerText')
    t.close()
    utc=datetime.datetime.now(datetime.UTC).strftime('%H:%M')
    print('=====',utc,url,'\n -> ',href[:150])
    for kw in ['Subtotal','Discount','discount','Total','Order summary','Welcome','reduction','Shipping']:
        for m in list(re.finditer(kw,tx))[:2]:
            print('   [%s] %s'%(kw,tx[max(0,m.start()-150):m.start()+200].replace('\n',' | ')))
