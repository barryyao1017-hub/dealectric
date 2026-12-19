import json,os
import build_common as B
import build_p1, build_rest, build_ug, build_solar, build_dash
from collections import Counter
W=B.W; pages=[l.strip() for l in open(W+'/../a1.txt') if l.strip()]
VM={'correct':'correct','wrong':'wrong','internally inconsistent':'inconsistent','could not verify':'cnv'}
def esc(x): return str(x).replace('|','\\|').replace('\n',' ')
out=[]
out.append('# Blind audit a1 — live dealectric.com pages, store check day 2026-12-18\n')
out.append('Auditor a1. Pages fetched with curl at 18:54 UTC on 2026-12-19; stores read 18:57–20:32 UTC the same day, in the agent Chrome (background tabs, US exit, each store in USD) because curl from this Mac exits in Japan and most stores answered it with 429. Every `/go/` link was asked only for its redirect with the linkcheck bot agent (162 distinct links, all 302) and its store URL compared with `offers.json`; no `/go/` or tagged Amazon link was opened. Codes were tested in the stores\' carts through cart links, never past the first checkout step.\n')
out.append('How claims are counted: one claim per price, per stock or ship note, per code cell (code, saving and after-code price together, or "no code applies"), per distinct link, per arithmetic statement and per source line. A table row with no stock note is not counted as a separate stock claim unless the store showed it unavailable. Where the same sentence repeats on a page it is counted once unless it sits in a different part of the page (short answer, table, use table, sources).\n')
tot=Counter(); pj=[]
for p in pages:
    cl=B.CL.get(p,[]); c=Counter(VM[x['verdict']] for x in cl)
    pj.append(dict(page=p,checked=len(cl),correct=c['correct'],wrong=c['wrong'],inconsistent=c['inconsistent'],cnv=c['cnv'],pick=0)); tot.update(c)
out.append('## Totals\n\n| page | checked | correct | wrong | inconsistent | could not verify | pick |\n|---|---|---|---|---|---|---|')
for x in pj: out.append('| %s | %d | %d | %d | %d | %d | %d |'%(x['page'],x['checked'],x['correct'],x['wrong'],x['inconsistent'],x['cnv'],x['pick']))
out.append('| **all** | %d | %d | %d | %d | %d | 0 |\n'%(sum(tot.values()),tot['correct'],tot['wrong'],tot['inconsistent'],tot['cnv']))
NOTES={'black-friday-3d-printer-deals':'Notes that are not counted as findings: several rows share one store page whose default selection is a dearer configuration than the row (Bambu Lab A1 opens on the A1 Combo at $359, H2D on the AMS Combo at $1,649, H2S on the AMS Combo at $1,299, P2S on the Combo at $649, X2D on the AMS Combo at $799; Creality K2 Pro opens on the K2 Pro Combo at $749); the row\'s configuration is one click away on the same page, so the links are counted correct. The table lists the same product more than once under one name (Bambu Lab P2S three times, A1 mini, X2D and S1 twice, Revopoint MetroX twice). No pick on this page.',
'best-open-ear-headphones-with-mic':'Pick check: the header Pick and the short answer name the same product (Shokz OpenComm2 2025) and it is in stock on Amazon at the stated price. No pick problem.',
'ugreen-discount-codes':'Every product row was read on UGREEN\'s US stores (us.ugreen.com and ai.ugreen.com). UGREEN prints a product code on 14 in-stock product pages that this page marks "no code applies"; each of those codes was entered in the cart and accepted. The banner code 26XMAS was tried on every other in-stock "no code applies" row: it took money off one (the Nexode 200W power bank) and nothing off the rest.',
'3dmakerpro-lynx-3d-scanner':'',
'best-solar-generator-kit-under-700':'Pick check: the header Pick and the short answer name the same kit (ALLPOWERS P1800 + SF200). It can still be ordered, so this is not counted as a pick problem, but ALLPOWERS now sells it as a pre-order with dispatch from Jan 11, 2027, which removes the reason the page gives for picking it ("for delivery in December").',
'3dmakerpro-seal-lite-3d-scanner':'All five wrong claims have one cause: the page carries the Seal Lite at $359, the store\'s crossed-out regular price; the store sells it at $215.',
'best-dash-cam-under-75-dollars':'Pick check: header Pick and short answer agree (DDPAI MINI Pro 4K + Hardwire Kit), in stock at $69, code works. No pick problem.'}
for p in pages:
    cl=B.CL.get(p,[]); fi=[f for f in B.FI if f['page']==p]
    out.append('\n## %s\n\nhttps://dealectric.com/%s — %d claims checked, %d findings.\n'%(p,p,len(cl),len(fi)))
    if NOTES.get(p): out.append(NOTES[p]+'\n')
    out.append('| # | claim | where | store value | verdict |\n|---|---|---|---|---|')
    for i,x in enumerate(cl,1): out.append('| %d | %s | %s | %s | %s |'%(i,esc(x['claim']),esc(x['where']),esc(x['store']),x['verdict']))
    if fi:
        out.append('\n### Findings\n')
        for i,f in enumerate(fi,1):
            out.append('**%s-%d — %s**\n- Page text: "%s"\n- Where: %s\n- Store now: %s\n- Read: %s UTC, 2026-12-19\n- Corrected wording: %s\n'%(p,i,{'wrong':'wrong','inconsistent':'internally inconsistent','cnv':'could not verify','pick':'pick problem'}[f['verdict']],f['quote'],f['where'],f['store'],f['read_utc'],f['fix']))
    else: out.append('\nNo findings.\n')
J={'pages':pj,'findings':B.FI}
out.append('\n```json\n'+json.dumps(J,ensure_ascii=False)+'\n```\n')
open(W+'/../a1-results.md','w').write('\n'.join(out))
for x in pj: print(x)
print('total',sum(tot.values()),dict(tot),'findings',len(B.FI), Counter(f['verdict'] for f in B.FI))
