import sys,time,json
sys.path.insert(0,'tools'); import codesweep as C
url=sys.argv[1]; js=sys.argv[2]; wait=float(sys.argv[3]) if len(sys.argv)>3 else 6
t=C.Tab(url)
try:
    time.sleep(wait)
    print(time.strftime('%H:%M',time.gmtime()), t.eval("location.href"))
    r=t.eval(js)
    print(r if isinstance(r,str) else json.dumps(r,indent=1))
finally:
    t.close()
