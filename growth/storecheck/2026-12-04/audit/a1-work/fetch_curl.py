import json,subprocess,sys,os,time,hashlib,urllib.parse as U
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
S=json.load(open('store_urls.json'))
hosts=sys.argv[1:]
log=open('store/fetch_log.tsv','a')
for h in hosts:
    for u in S[h]:
        key=hashlib.md5(u.encode()).hexdigest()[:12]
        for ext,suf in (('.js','js'),('','html')):
            fn=f'store/{key}.{suf}'
            if os.path.exists(fn) and os.path.getsize(fn)>500: continue
            r=subprocess.run(['curl','-s','-L','-A',UA,'-H','Accept-Language: en-US,en;q=0.9','-o',fn,'-w','%{http_code}\t%{url_effective}',u+ext],capture_output=True,text=True)
            log.write(f"{time.strftime('%H:%M:%S',time.gmtime())}\t{u+ext}\t{fn}\t{r.stdout}\n"); log.flush()
            time.sleep(0.4)
