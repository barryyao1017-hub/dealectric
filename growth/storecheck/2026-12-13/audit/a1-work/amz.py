import sys,time,json,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
JS="""(()=>{const q=s=>{const e=document.querySelector(s);return e?e.innerText.trim().replace(/\\s+/g,' '):null};
return JSON.stringify({asin:(document.querySelector('#ASIN')||{}).value,title:q('#productTitle'),
price:q('#corePrice_feature_div .a-offscreen')||q('#corePriceDisplay_desktop_feature_div .a-offscreen')||q('#apex_desktop .a-offscreen'),
pricebox:q('#corePriceDisplay_desktop_feature_div')||q('#corePrice_desktop'),
avail:q('#availability'),merchant:q('#merchantInfoFeature_feature_div')||q('#merchant-info')||q('#tabular-buybox'),
delivery:q('#mir-layout-DELIVERY_BLOCK')||q('#deliveryBlockMessage'),
nofeat:q('#outOfStockBuyBox_feature_div')||q('#buybox-see-all-buying-choices'),
coupon:q('#promoPriceBlockMessage_feature_div')||q('#couponBadgeRegularVpc'),
variant:q('#variation_color_name')||q('#twister'),
})})()"""
for a in sys.argv[1:]:
    t=C.Tab('https://www.amazon.com/dp/'+a); time.sleep(9)
    r=json.loads(t.eval(JS)); r['href']=t.eval('location.href'); r['utc']=datetime.datetime.now(datetime.UTC).strftime('%H:%M')
    t.close()
    print(a,json.dumps(r,indent=1)[:1500])
