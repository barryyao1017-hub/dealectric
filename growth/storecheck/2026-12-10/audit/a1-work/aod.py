#!/usr/bin/env python3.12
import sys,time,re,datetime,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
for asin in sys.argv[1:]:
    t=C.Tab(f'https://www.amazon.com/dp/{asin}?aod=1&th=1')
    try:
        time.sleep(11)
        print('=====',asin,'READ_UTC',datetime.datetime.now(datetime.UTC).strftime('%H:%M'), t.eval("(document.querySelector('#productTitle')||{}).innerText||document.title").strip()[:90])
        js=r"""(()=>{const d=document;const out=[];
        d.querySelectorAll('#aod-pinned-offer, #aod-offer').forEach(o=>{const g=s=>{const e=o.querySelector(s);return e?e.textContent.replace(/\s+/g,' ').trim():null};
        out.push([g('.a-price .a-offscreen')||g('.a-price'),g('[id^=aod-offer-heading]'),g('#aod-offer-soldBy .a-col-right')||g('#aod-offer-soldBy'),g('#aod-offer-shipsFrom .a-col-right'),(g('[id*=DELIVERY_BLOCK]')||'').slice(0,140)].join(' | '))});
        const c=d.querySelector('#aod-container')||d.querySelector('#all-offers-display');
        return JSON.stringify({total:(d.querySelector('#aod-total-offer-count')||{}).value||null,offers:out,txt:c?c.innerText.replace(/\s+/g,' ').slice(0,500):'NO AOD CONTAINER'})})()"""
        r=json.loads(t.eval(js)); print(' total',r['total'])
        for o in r['offers']: print('  ',o[:330])
        if not r['offers']: print(r['txt'])
    finally: t.close()
    time.sleep(2)
