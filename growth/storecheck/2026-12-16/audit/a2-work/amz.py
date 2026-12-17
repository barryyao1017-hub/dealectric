import sys,time,json,datetime; sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
for asin in sys.argv[1:]:
    t=C.Tab('https://www.amazon.com/dp/'+asin); time.sleep(10)
    try:
        print('=====',asin,datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC'))
        print('href:',t.eval("location.href"))
        js=r"""
        (()=>{const g=s=>{const e=document.querySelector(s);return e?(e.innerText||e.value||'').trim().replace(/\s+/g,' ').slice(0,400):null};
        const asinEl=document.querySelector('#ASIN, input[name=ASIN]');
        return JSON.stringify({title:g('#productTitle'),asin:asinEl?asinEl.value:null,
          deliverTo:g('#glow-ingress-block'),
          corePrice:g('#corePrice_feature_div'),priceToPay:g('.priceToPay, #corePriceDisplay_desktop_feature_div .a-price .a-offscreen'),
          apex:g('#apex_desktop'),
          availability:g('#availability'),outOfStock:g('#outOfStock'),
          merchant:g('#merchantInfoFeature_feature_div')||g('#merchant-info'),
          offerDisplay:g('#offer-display-features'),
          buybox:g('#buybox')?g('#buybox').slice(0,700):null,
          delivery:g('#mir-layout-DELIVERY_BLOCK'),
          returns:g('#returnsInfoFeature_feature_div')||g('#productSupportAndReturnPolicy_feature_div'),
          twister:g('#twister_feature_div')?g('#twister_feature_div').slice(0,400):null,
          captcha:!!document.querySelector('form[action*=validateCaptcha]'),
          docTitle:document.title},null,1)})()
        """
        print(t.eval(js))
        open(f'{sys.path[0]}/../../../dev/null','a').close() if False else None
        txt=t.eval("document.body.innerText"); open('/Users/jiayiyao/Desktop/dealectric/.claude/worktrees/storecheck-2026-12-16/growth/storecheck/2026-12-16/audit/a2-work/amz-'+asin+'.txt','w').write(txt or '')
    finally: t.close()
    time.sleep(2)
