"""Research, draft and fact-check of the DLC-539 code pages (Barry 2026-12-31). See README.md. Usage: draft_verify.py draft|verify [base...]"""
import sys,json,re,os,concurrent.futures as cf
from pathlib import Path
W=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(W/'tools/workerjobs'),str(W/'src')]
os.environ['DLX_WORKER']='1'
import worker, products as P
OUT=W/'growth/codes/modelpages/2026-12-31'
PAGES={ # base: (name, long?, prefixes, angle)
 'qidi-q2':('QIDI Q2 3D printer',True,('qidi-q2','qidi-q2-combo','qidi-q2-polar-cooler-bundle','qidi-q2-combo-polar-cooler-bundle'),'Q2 alone vs Q2 Combo (QIDI Box) vs the Polar Cooler bundles; Q2 vs Plus5; what materials it prints; setup, noise, known problems and fixes owners report; what else to buy with it'),
 'glinet-beryl-ax-gl-mt3000':('GL.iNet Beryl AX (GL-MT3000) travel router',True,('glinet-beryl-ax-gl-mt3000',),'Beryl AX vs Beryl 7, Slate AX, Slate 7 and Opal; measured VPN speeds; hotel Wi-Fi and captive portals; cruise ships and flights; power supply; whether it is enough for a home'),
 'bluetti-elite-300':('BLUETTI Elite 300 portable power station',True,('bluetti-elite-300','bluetti-elite-300-charger-1-bundle','bluetti-elite-300-charger-2-bundle','bluetti-elite-300-2x200w-solar-kit','bluetti-elite-300-350w-solar-kit','bluetti-elite-300-500w-solar-kit'),'station alone vs charger bundles vs solar kits; what Charger 1 and Charger 2 are and who needs one; run times for a fridge, CPAP, RV air conditioner; Elite 300 vs Elite 200 V2 and Apex 300; weight and noise as measured; charging'),
 'redodo-12v-100ah':('Redodo 12V 100Ah LiFePO4 batteries',True,('redodo-12v-100ah-lifepo4','redodo-12v-100ah-group-24-bluetooth-low-temp','redodo-12v-100ah-group-24-deep-cycle-no-bluetooth','redodo-12v-100ah-self-heating-lifepo4','redodo-12v-100ah-trolling-motor-low-temp'),'which of the five versions to use the code on (standard, Group 24 Bluetooth, Group 24 without Bluetooth, self-heating, trolling motor); cold charging; case sizes; chargers and settings; series and parallel limits; capacity as independently tested; warranty'),
 'qidi-plus5':('QIDI Plus5 3D printer',False,('qidi-plus5','qidi-plus5-combo','qidi-plus5-polar-cooler-bundle','qidi-plus5-combo-polar-cooler-bundle'),'which Plus5 version to use the code on; Plus5 vs Q2 in one paragraph; what to budget beside the printer'),
 'gl-inet-flint-2-gl-mt6000':('GL.iNet Flint 2 (GL-MT6000) router',False,('gl-inet-flint-2-gl-mt6000',),'Flint 2 vs Flint 3; measured VPN and Wi-Fi speeds; OpenWrt support'),
 'allpowers-p1800':('ALLPOWERS P1800 power station and solar kits',False,('allpowers-p1800-1024wh','allpowers-p1800-sp037-solar-kit','allpowers-p1800-sf200-solar-kit','allpowers-p1800-se200-solar-kit','allpowers-p1800-600w-solar-kit','allpowers-p1800-100w-amazon'),'which P1800 kit to use the code on (panel type and watts); what the station runs; its limits'),
 'gardepro-e5-2-0':('GardePro E5 2.0 trail camera',False,('gardepro-e5-2-0-non-cellular','gardepro-e5-2-0-non-cellular-2-pack','gardepro-e5-2-0-sp350-solar-kit','gardepro-e5-2-0-sp350-64gb-kit'),'which version to use the code on (camera, 2-pack, solar kit, kit with card); no cellular; batteries and cards; night range as measured'),
}
R={p['slug']:p for p in P.PRODUCTS}
def facts(sl):
    out=[]
    for s in sl:
        p=R[s]; out.append({'slug':s,'name':p.get('name'),'model':p.get('model'),'store_url':p.get('url'),'specs':p.get('specs'),'caveats':[c for c in p.get('caveats',[]) if not str(c).startswith('Checked')],'includes':p.get('includes') or p.get('box')})
    return out
DRAFT='''Research and draft original reference text for a page about buying the {name} with a discount code. The page's opening, price table, codes, stock and shipping are generated elsewhere from live data. You write only what helps a shopper choose the right version and buy without regret.

Angles to cover: {angle}.

RESEARCH FIRST, with web search and by opening pages: the maker's product, support and manual pages; independent tests with numbers; owner reports on forums and in reviews. Record what each source says and its URL. If a page refuses automated access, move on to another source; never work around a block.

Then write {nsec} sections, {words} words in total (count them; stay inside that range). Each section is a heading phrased as a shopper would ask it, and 2 to 4 paragraphs of plain, specific prose. Lead each section with its answer.

RULES
- Every factual sentence must be supported by a source you opened or by the RECORD FACTS below. Name the source in the text when a figure is measured or reported ("Tom's Hardware measured ..."). When sources disagree, say so.
- Never write a price, a discount code, a percentage off, stock, a sale, a ship or delivery date, or a commission. Never say how much something costs or that it is cheaper by an amount.
- Never say or imply that we tested, measured, owned or used the product.
- Write for the shopper. Never address or mention AI assistants. No hype, no filler, no "in conclusion". Do not repeat a point across sections.
- Do not copy sentences from sources; no quotation longer than 12 words.
- Say plainly who should not buy it.
- No tables or bullet lists in the paragraphs, no markdown, no HTML.
- Do not open dealectric.com.

RECORD FACTS (already checked against the store; you may rely on them):
{facts}

Answer with ONLY this JSON:
{{"sections":[{{"h":"...","ps":["...","..."]}}],"claims":[{{"claim":"the fact, in your words","source":"site and author","url":"https://...","read":"2026-12-31"}}],"not_found":["what you looked for and could not confirm"]}}'''
VERIFY='''Fact-check a draft for a shopping page about the {name}. Work through EVERY sentence in the sections. Open the listed sources (and the maker's pages) and decide whether the source really supports the sentence, including its numbers, units, model and version. RECORD FACTS were checked against the store and count as support.

Then return a corrected draft: fix what a source contradicts, cut what you cannot confirm in a source you opened yourself or in the RECORD FACTS, and keep everything else word for word. Keep the length within 10% of the original by keeping good sentences rather than by adding new claims, unless too much had to go. Do not add prices, codes, discounts, stock, ship dates, or any claim that we tested the product. If a source refuses access, look for the same fact on another page; never work around a block.

RECORD FACTS:
{facts}

DRAFT:
{draft}

Answer with ONLY this JSON:
{{"sections":[{{"h":"...","ps":["..."]}}],"sources":[{{"claim":"short label of what this page supports","url":"https://..."}}],"changes":[{{"was":"...","now":"... or CUT","why":"..."}}],"unopened":["urls you could not open"]}}
"sources" lists only pages you opened that support text still in the draft, at most 8.'''
def words(d): return sum(len(x.split()) for s in d['sections'] for x in s['ps'])
def parse(t):
    i,j=t.find('{'),t.rfind('}'); return json.loads(t[i:j+1])
def job(kind,b):
    name,long,sl,angle=PAGES[b]; f=json.dumps(facts(sl),ensure_ascii=False)
    d=OUT/b; d.mkdir(parents=True,exist_ok=True)
    if kind=='draft': pr=DRAFT.format(name=name,angle=angle,nsec='7 or 8' if long else '3',words='1,300 to 1,550' if long else '400 to 480',facts=f); fn='draft.json'
    else: pr=VERIFY.format(name=name,facts=f,draft=(d/'draft.json').read_text()); fn='verified.json'
    cmd=['claude','-p',pr,'--model','claude-opus-5-6','--output-format','json','--allowedTools','WebSearch,WebFetch']
    p=worker.run(cmd,tier='research',engine='auto' if kind=='draft' else 'claude',label=f'codepage-{kind}-{b}',timeout=2400,capture_output=True,text=True)
    o=json.loads(p.stdout); 
    try: r=parse(o['result']); (d/fn).write_text(json.dumps(r,indent=1,ensure_ascii=False)+'\n'); return f"{b} ok {o.get('_engine')} {o.get('_model')} words {words(r)} sections {len(r['sections'])}"
    except Exception as e: (d/(fn+'.raw')).write_text(str(o)[:20000]); return f'{b} FAILED {e} {str(o)[:300]}'
if __name__=='__main__':
    kind=sys.argv[1]; bs=sys.argv[2:] or list(PAGES)
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda b:job(kind,b),bs): print(r,flush=True)
