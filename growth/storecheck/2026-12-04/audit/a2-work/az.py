"""Amazon listing read, one background tab per ASIN, untagged. usage: az.py ASIN [ASIN...]"""
import sys,time,json,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
JS=r"""(()=>{const q=s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\s+/g,' ').trim():null};
const o={href:location.href,title:q('#productTitle'),asin:(document.querySelector('#ASIN')||{}).value||null,
 byline:q("#bylineInfo"),
 canonical:(document.querySelector('link[rel=canonical]')||{}).href||null,
 price:q('#corePrice_feature_div .a-offscreen')||q('#corePriceDisplay_desktop_feature_div .aok-offscreen')||q('#corePriceDisplay_desktop_feature_div .a-offscreen')||q('#price_inside_buybox')||q('#apex_desktop .a-offscreen'),
 priceBlock:q('#corePriceDisplay_desktop_feature_div')||q('#corePrice_feature_div'),
 coupon:q('#promoPriceBlockMessage_feature_div')||q('.couponLabelText'),
 availability:q('#availability'),outOfStock:q('#outOfStock'),
 delivery:q('#mir-layout-DELIVERY_BLOCK')||q('#deliveryBlockMessage'),
 merchant:q('#merchantInfoFeature_feature_div')||q('#merchant-info'),
 offerDisplay:q('#offer-display-features'),
 buybox:(q('#buybox')||'').slice(0,700),
 buyingOptions:q('#buybox-see-all-buying-choices')||q('#olpLinkWidget_feature_div'),
 twister:(q('#twister_feature_div')||q('#twister-plus-inline-twister')||'').slice(0,400),
 addToCart:!!document.querySelector('#add-to-cart-button'),
 deliverTo:q('#glow-ingress-line2'),
 captcha:/captcha|not a robot|Enter the characters/i.test(document.body.innerText.slice(0,600))};
return JSON.stringify(o,null,1)})()"""
for asin in sys.argv[1:]:
    t=C.Tab('https://www.amazon.com/dp/'+asin)
    try:
        time.sleep(9)
        print('=====',asin,'READ_UTC',datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S'))
        print(t.eval(JS))
    except Exception as e: print('ERR',e)
    finally: t.close()
