#!/usr/bin/env python3.12
import sys,time,re,datetime,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
JS=r"""(()=>{const g=s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\s+/g,' ').trim():null};
return JSON.stringify({href:location.href,title:g('#productTitle'),asin:(document.querySelector('#ASIN')||{}).value||null,
loc:g('#glow-ingress-block'),price:g('#corePrice_feature_div .a-offscreen')||g('#corePriceDisplay_desktop_feature_div .a-price .a-offscreen')||g('#corePrice_desktop .a-offscreen'),
priceblock:g('#corePriceDisplay_desktop_feature_div'),apex:g('#apex_desktop'),
avail:g('#availability'),outofstock:g('#outOfStock'),buybox:(g('#desktop_buybox')||'').slice(0,900),
merchant:g('#merchantInfoFeature_feature_div')||g('#offer-display-features'),delivery:g('#mir-layout-DELIVERY_BLOCK')||g('#deliveryBlockMessage'),
olp:g('#olpLinkWidget_feature_div')||g('#buybox-see-all-buying-choices')||g('#dynamic-aod-ingress-box'),twister:(g('#twister_feature_div')||'').slice(0,500),
captcha:!!document.querySelector('form[action*="validateCaptcha"]'),doctitle:document.title.slice(0,150)})})()"""
for asin in sys.argv[1:]:
    t=C.Tab('https://www.amazon.com/dp/'+asin)
    try:
        time.sleep(9)
        r=json.loads(t.eval(JS))
        print('=====',asin,'READ_UTC',datetime.datetime.now(datetime.UTC).strftime('%H:%M'))
        for k,v in r.items():
            if v not in (None,'',False): print(f'  {k}: {v}')
    finally:
        t.close()
    time.sleep(2)
