import sys,json,re
sys.path[:0]=['tools','tools/pageflow','src','growth/evals']
import abpage as A, common as C, driver as D
BASE='growth/pageflow/rework-pilot-2026-12-30'
LINEQ={'iphone-17-25w-wireless-charger':'Which wireless charger gives my 25 W iPhone its full 25 W?'}
rows={r['slug']:r for r in json.load(open('/private/tmp/claude-501/s/449021717577/scratchpad/an/rows.json'))}
def title(slug):
    w=slug.split('-')[:6]; t=' '.join(w)
    while len(t)>=50: w=w[:-1]; t=' '.join(w)
    return t.capitalize()
out={}
for slug in sys.argv[1:]:
    h=A.jload(A.pdir(slug)/'harvest.json'); ex=A._existing(slug); cid=rows[slug]['cluster']
    q=LINEQ.get(slug) or next((c['typed'] for c in (h or {}).get('chats',[]) if c.get('typed')), None) or (A._existing(slug) or {}).get('h1') or slug.replace('-',' ')
    angles='\n'.join(f'- **{k}. {n}**: {w}' for k,(n,w) in A.ANGLES.items())
    b=f"""# Research brief: rework of dealectric.com/{slug}

Today: {A.today()}. Region: United States (US stores, US prices in USD, US models).

## Why this research
Dealectric (dealectric.com) is an affiliate site for consumer electronics whose pages are read by AI shopping assistants.
This page has been live {rows[slug]['age']} days. ChatGPT fetched it {rows[slug]['reads28']} times in the last 28 days but no shopper arrived.
It is being rebuilt at the same URL. The rebuilt page must hold at least one fact the answer needs that none of the pages
ChatGPT already finds for this question states, fully sourced.

## The shopper question
{q}

## The research angles (the notes must say which angle each finding belongs to)
{angles}

## Rules for every finding
{A.COMMON_RULES.replace('TOOLS', str(A.ROOT/'tools'))}
(The last rule's "final message is one JSON object" does not apply here: write notes as your research instructions say.)
- Record for every figure: product (brand and exact model), label, value with unit, source URL you opened, source title, date read, and a note on method or arithmetic.
- Also record what you looked for and could not source, in a section "Unsourced". Never guess.
- Read the cited rival pages below first, and say for your best finding whether any of them already states it.

## What ChatGPT did with this question (saved app chats; may be weeks old)
{A._harvest_text(h) if h and h.get('chats') else '(no saved chat)'}

## Our current page (being rebuilt)
{json.dumps({k: ex.get(k) for k in ('title','h1','desc','answer','columns','rows')}, ensure_ascii=False)[:6000]}

## {C.clusters()[cid]['name'].capitalize()} we link (slug | name | program | store price | link price | specs), read {A.today()}
{C.ours_table(cid)}

{D.program_brands_line()}
"""
    open(f'{BASE}/briefs/{slug}.md','w').write(b); out[slug]={'title':title(slug),'q':q,'chars':len(b)}
print(json.dumps(out,indent=1))
