import sys,time,json
sys.path.insert(0,'.'); import rd
JS=r"""(()=>{const q=s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\s+/g,' ').trim():null};
const asin=(document.querySelector('#ASIN')||{}).value||(location.href.match(/\/dp\/([A-Z0-9]{10})/)||[])[1];
return JSON.stringify({href:location.href.slice(0,140),asin,title:q('#productTitle'),
 price:q('#corePrice_feature_div .a-offscreen')||q('#corePriceDisplay_desktop_feature_div .a-price .a-offscreen')||q('#corePriceDisplay_desktop_feature_div .aok-offscreen'),
 priceBlock:(q('#corePriceDisplay_desktop_feature_div')||q('#corePrice_feature_div')||'').slice(0,200),
 apex:(q('#apex_desktop')||'').slice(0,250),
 avail:q('#availability'),outOfStock:(q('#outOfStock')||'').slice(0,200),
 merchant:(q('#merchantInfoFeature_feature_div')||q('#merchant-info')||'').slice(0,200),
 offerDisplay:(q('#offer-display-features')||'').slice(0,300),
 buybox:(q('#buybox')||'').slice(0,700),
 deliverTo:q('#glow-ingress-block'),
 twister:(q('#twister_feature_div')||q('#twister-plus-inline-twister')||'').slice(0,600),
 coupon:(q('#promoPriceBlockMessage_feature_div')||'').slice(0,200),
 captcha:/captcha|Enter the characters/i.test(document.body.innerText.slice(0,500))})})()"""
for a in sys.argv[1:]:
    print('read_utc',time.strftime('%H:%M',time.gmtime()),a)
    for o in rd.read('https://www.amazon.com/dp/'+a,10,[JS],own=False):
        try: print(json.dumps(json.loads(o),indent=1))
        except Exception: print(o)
    time.sleep(3)
