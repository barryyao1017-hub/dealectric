from rd2 import *
def co2(url,maxw=80):
    ctx=C.new_context()
    try:
        t=C.Tab(url,ctx); x=''; e=time.monotonic()+maxw
        while time.monotonic()<e:
            time.sleep(4); x=safe(t,TXT) or ''
            if 'Out of stock' in x or re.search(r'Total \| USD',x): time.sleep(8); x=safe(t,TXT); break
        t.close(); i=x.find('Out of stock'); j=x.find('Order summary')
        print('## CO2',url,now()); 
        if i>=0: print('  OOS:',x[i:i+500])
        print('  SUM:',x[j:j+900] if j>=0 else x[-600:],flush=True)
    finally: C.dispose_context(ctx)
if __name__=='__main__':
    B='https://www.bluettipower.com/cart/%s?discount=DEALECTRIC'
    for u in ['45427542491355:1,48836183392475:1','45791800885467:1,48836183392475:1','45791800885467:1','47351650091227:1','51033777897691:1']: co2(B%u)
