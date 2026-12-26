from rd import *
import re
J="""(async()=>{const o={};o.shop=window.Shopify&&{c:Shopify.currency,co:Shopify.country};const p=location.pathname.split('/products/')[1];const d=await (await fetch('/products/'+p+'.js')).json();o.v=d.variants.map(v=>[v.id,v.title,v.price/100,(v.compare_at_price||0)/100,v.available]);return JSON.stringify(o)})()"""
for p in ['ac180','bluetti-sp200l-solar-panel-200w','bluetti-solar-extension-cable','elite-100-v2-200w-solar','apex300-solar-charging-cable','bluetti-premium-100-v2-portable-power-station?variant=49161674326235','apex-200-b500k','ac180?variant=45427542491355','ac180?variant=45791800885467']:
    try:
        r=read('https://www.bluettipower.com/products/'+p,js=J,name='blu-'+re.sub(r'\W','_',p)+'.json')
        print('##',p,r['t'],r['url'],r['title']); print(r['js'])
        for l in r['text'].split('\n'):
            if re.search(r'ship|pre-?order|sold out|notify|in stock|out of stock|add to cart|buy now|unavailable|late |early |mid-|2027|1\.\d\d',l,re.I) and len(l)<400: print('   |',l.strip())
    except Exception as e: print('##',p,'ERR',e)
