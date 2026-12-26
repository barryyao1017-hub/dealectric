from rd2 import *
B='https://www.bluettipower.com/cart/%s?discount=DEALECTRIC'
for u in ['45791800885467:1,48836183392475:1','45427542491355:1,48836183392475:1','45791800885467:1','44099774480603:1','47048301347035:1','49161674326235:1','51033777897691:1','46104316248283:1','47351650091227:1']: checkout(B%u)
r=page('https://www.bluettipower.com/products/ac180?variant=45791800885467',shot='ac180.png'); print(r['t'],r['url'],r['text'][:2500])
r=page('https://www.bluettipower.com/products/apex300-solar-charging-cable',shot='cable.png'); print(r['t'],r['url'],r['text'][:1200])
