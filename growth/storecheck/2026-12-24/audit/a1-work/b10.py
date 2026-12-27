from rd2 import *
ctx=C.new_context()
try:
    t=C.Tab('https://nuphy.com/products/nuphy-air75-he-magnetic-switch-gaming-keyboard',ctx); time.sleep(20)
    x=safe(t,TXT) or ''; i=x.find('out of 102'); print(now(), x[i-200:i+1500])
    print([m.group(0) for m in re.finditer(r'.{0,60}(129|110)\.?\d*.{0,60}',x)][:10])
    print(safe(t,"JSON.stringify([...document.querySelectorAll('script[type=\"application/ld+json\"]')].map(s=>(s.textContent.match(/\"price\":\"?[0-9.]+|availability\":\"[^\"]+/g)||[]).slice(0,6)))"))
    t.close()
finally: C.dispose_context(ctx)
