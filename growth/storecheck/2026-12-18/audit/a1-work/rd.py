import sys,time,json,os,re
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
W=os.path.dirname(os.path.abspath(__file__))
CTXF=os.path.join(W,'ctx.txt')
def ctx():
    if os.path.exists(CTXF): return open(CTXF).read().strip()
    c=C.new_context(); open(CTXF,'w').write(c); return c
def tab(url,wait=6):
    t=C.Tab(url,context=ctx()); time.sleep(wait); return t
def now(): return time.strftime('%H:%M',time.gmtime())
