import rd,json,time,sys,os
os.makedirs('amz',exist_ok=True)
JS=r"""(()=>{const q=s=>{const e=document.querySelector(s);return e?e.innerText.trim().replace(/\s+/g,' '):null};
const price=q('#corePrice_feature_div .a-price .a-offscreen')||q('#corePriceDisplay_desktop_feature_div .a-price .a-offscreen')||q('#apex_desktop .a-price .a-offscreen')||q('.priceToPay .a-offscreen')||q('#price_inside_buybox');
const asin=(document.querySelector('input#ASIN')||{}).value||null;
return JSON.stringify({href:location.href,title:q('#productTitle'),asin:asin,price:price,avail:q('#availability'),merchant:q('#merchantInfoFeature_feature_div')||q('#fulfillerInfoFeature_feature_div')||q('#offer-display-features'),
 nofeat:/No featured offers available/i.test(document.body.innerText),olp:q('#olpLinkWidget_feature_div')||q('#buybox-see-all-buying-choices'),deliver:q('#glow-ingress-line2'),captcha:/Enter the characters you see below|Type the characters/i.test(document.body.innerText),
 dog:/Sorry! We couldn't find that page/i.test(document.body.innerText),list:q('#corePriceDisplay_desktop_feature_div .basisPrice .a-offscreen'),byline:q('#bylineInfo'),twister:(q('#twister_feature_div')||q('#twister-plus-inline-twister')||'').slice(0,200)})})()"""
out={}
for a in sys.argv[1:]:
    t=rd.tab('https://www.amazon.com/dp/'+a,9)
    try: r=json.loads(t.eval(JS))
    except Exception as e: r={'err':str(e)}
    finally: t.close()
    r['read_utc']=rd.now(); json.dump(r,open('amz/%s.json'%a,'w'))
    print('==',a,r['read_utc'],'landed',r.get('asin'),'|',(r.get('title') or '')[:110]); print('    price',r.get('price'),'list',r.get('list'),'| avail',(r.get('avail') or '')[:60],'| nofeat',r.get('nofeat'),'|',(r.get('merchant') or '')[:70],'| captcha',r.get('captcha'),'dog',r.get('dog'),'|',r.get('deliver'),'|',(r.get('byline') or '')[:40])
    time.sleep(2)
