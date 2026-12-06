import sys,re,html,subprocess,os,json,time
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
def co(u,name):
    cj=f'cj_{name}.txt'
    if os.path.exists(cj): os.remove(cj)
    r=subprocess.run(['curl','-sL','--compressed','-A',UA,'-H','Accept-Language: en-US,en;q=0.9','-c',cj,'-b',cj,'-o',f'co_{name}.html','-w','%{http_code} %{url_effective}',u],capture_output=True,text=True)
    b=html.unescape(open(f'co_{name}.html',errors='replace').read())
    print('==',name,time.strftime('%H:%M:%S',time.gmtime()),r.stdout[:140])
    print('  title:',re.findall(r'<title>([^<]*)',b)[:1])
    print('  $:',list(dict.fromkeys(re.findall(r'\$\s?\d[\d,]*\.\d\d',b)))[:20])
    for k in ['totalAmount','subtotalBeforeTaxesAndShipping','totalAmountAfterDiscounts','totalAmountBeforeReductions']:
        print('  ',k,list(dict.fromkeys(re.findall(k+r'":\{(?:"value":\{)?"amount":"([\d.]+)","currencyCode":"(\w+)"',b))))
    print('  codes:',list(dict.fromkeys(re.findall(r'"discount":\{"title":"([^"]*)","code":"([^"]*)"',b))), list(dict.fromkeys(re.findall(r'"code":"([^"]+)","__typename":"DiscountCodeTrigger"',b))))
    print('  merch:',list(dict.fromkeys(re.findall(r'"title":"([^"]{5,140})","subtitle":("[^"]*"|null)',b)))[:6])
    print('  errs:',list(dict.fromkeys(re.findall(r'(DISCOUNT_[A-Z_]+|discount code[^"<]{0,120}|isn.t (?:valid|available)[^"<]{0,80})',b)))[:6])
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,u=a.split('=',1); co(u,n)
