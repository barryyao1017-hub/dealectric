import sys,time,json,os
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
JS=r"""(() => {
 const q=s=>{const e=document.querySelector(s);return e?(e.innerText||'').trim():null};
 const qt=s=>{const e=document.querySelector(s);return e?(e.textContent||'').trim():null};
 return JSON.stringify({
  href:location.href, title:document.title,
  productTitle:q('#productTitle'),
  asin:(document.querySelector('#ASIN')||{}).value||null,
  price:qt('#corePriceDisplay_desktop_feature_div .priceToPay .a-offscreen')||qt('#corePriceDisplay_desktop_feature_div .a-price .a-offscreen')||qt('#corePrice_feature_div .a-offscreen')||qt('#corePrice_desktop .a-offscreen'),
  priceBlock:q('#corePriceDisplay_desktop_feature_div')||q('#corePrice_feature_div')||q('#corePrice_desktop'),
  availability:q('#availability'),
  outOfStock:q('#outOfStock'),
  merchant:q('#offer-display-features')||q('#merchantInfoFeature_feature_div')||q('#tabular-buybox'),
  buybox:(q('#buybox')||q('#desktop_buybox')||'').slice(0,1800),
  olp:q('#dynamic-aod-ingress-box')||q('#olpLinkWidget_feature_div')||q('#buybox-see-all-buying-choices'),
  coupon:q('#promoPriceBlockMessage_feature_div')||q('#couponBadgeRegularVpc'),
  twister:(q('#twister_feature_div')||q('#twister-plus-inline-twister')||'').slice(0,700),
  deliverTo:q('#glow-ingress-block')||q('#contextualIngressPtLabel_deliveryShortLine'),
  captcha:!!document.querySelector('form[action*="validateCaptcha"]'),
  bodyHead:(document.body.innerText||'').slice(0,600)
 });})()"""
asins=[l.strip() for l in open(sys.argv[1]) if l.strip()]
t=C.Tab('about:blank')
try:
    for a in asins:
        fn=f'amz/{a}.json'
        if os.path.exists(fn): continue
        try:
            t.call("Page.navigate",url=f'https://www.amazon.com/dp/{a}')
            time.sleep(7)
            end=time.time()+15
            while time.time()<end:
                try:
                    if t.eval("document.readyState")=='complete': break
                except Exception: pass
                time.sleep(1)
            o=json.loads(t.eval(JS)); o['utc']=time.strftime('%H:%M',time.gmtime()); o['asked']=a
        except Exception as e:
            o={'asked':a,'err':str(e)[:300]}
            try: t.close()
            except Exception: pass
            t=C.Tab('about:blank')
        json.dump(o,open(fn,'w'),indent=1)
        print(a,o.get('asin'),o.get('price'),(o.get('productTitle') or '')[:70],'|',(o.get('availability') or '')[:50],flush=True)
finally:
    t.close()
