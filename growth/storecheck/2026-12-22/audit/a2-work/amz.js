(()=>{const q=s=>{const e=document.querySelector(s);return e?e.innerText.trim().replace(/\s+/g,' '):null};
return JSON.stringify({title:q('#productTitle'),asin:(document.querySelector('input[name="ASIN"]')||{}).value||(location.href.match(/dp\/(\w{10})/)||[])[1],
price:q('#corePrice_feature_div .a-offscreen')||q('.priceToPay .a-offscreen')||q('#corePriceDisplay_desktop_feature_div .a-offscreen')||q('#price_inside_buybox'),
avail:q('#availability'),buybox:q('#buybox')&&q('#buybox').slice(0,600),loc:q('#glow-ingress-line2'),merchant:q('#merchantInfoFeature_feature_div')||q('#merchant-info')||q('#sellerProfileTriggerId'),
delivery:q('#mir-layout-DELIVERY_BLOCK'),outOfStock:q('#outOfStock'),nofeat:/No featured offers/.test(document.body.innerText),twister:q('#twister')&&q('#twister').slice(0,300)})})()
