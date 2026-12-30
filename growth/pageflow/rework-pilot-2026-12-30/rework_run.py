"""Rework pilot 2026-12-30: deep-research report + notes -> compose -> verify -> draft (-> apply with `apply`).
usage: rework_run.py draft <slug> "<research title>" | apply <slug>"""
import sys,json,re,datetime,os
sys.path[:0]=['tools','tools/pageflow','src','growth/evals']
import abpage as A, common as C, driver as D
A.MODELS=[("claude-opus-5-6","high")]          # Barry 12-30: Opus 5.6 high for the pilot
BASE=A.ROOT/'growth/pageflow/rework-pilot-2026-12-30'
LINEQ={'iphone-17-25w-wireless-charger':'Which wireless charger gives my 25 W iPhone its full 25 W?'}
rows={r['slug']:r for r in json.load(open('/private/tmp/claude-501/s/449021717577/scratchpad/an/rows.json'))}
def cluster_rules(cid):
    c=C.clusters()[cid]; m=C.jload(C.MAPS/f"{cid}.json") or {}
    axes="; ".join(f"{a.get('rank')}. {a['label']}" for a in sorted(m.get("axes",[]),key=lambda a:a.get("rank",99))[:6])
    return (f"## Rules for this page ({c['name']}; from the cluster's decision map of {m.get('built','?')})\n{m.get('rules','')}\n"
            f"- What buyers of {c['name']} decide on, in order: {axes}.\n"+D.PAGE_RULES.format(noun=c["noun"],name=c["name"])+"\n\n"+D.PRICE_RULES.format(today=C.today()))
def draft(slug,title):
    d=A.pdir(slug); cid=rows[slug]['cluster']; A.REWORK.add(slug); D._REG[slug]={"cid":cid}
    h=A.jload(d/'harvest.json'); q=LINEQ.get(slug) or next((c['typed'] for c in (h or {}).get('chats',[]) if c.get('typed')), None) or (A._existing(slug) or {}).get('h1') or slug.replace('-',' ')
    keep=d/'history'/datetime.datetime.now().strftime('%Y-%m-%dT%H%M')
    for f in list(d.glob('angle-*.json'))+[d/n for n in('compose.json','verify.json','draft.json')]:
        if f.exists(): keep.mkdir(parents=True,exist_ok=True); f.rename(keep/f.name)
    rep=(BASE/'reports'/f'{title}.md').read_text()
    notes={f.name:f.read_text() for f in sorted((BASE/'research_notes'/title).glob('*.md'))}
    research=("## The research (a deep-research report synthesised from three researchers' notes covering the six angles A-F; "
              "the notes follow it and hold every figure with its source URL and read date)\n### Report\n"+rep[:50000]+"\n\n"
              +"\n\n".join(f"### Notes: {k}\n{v[:35000]}" for k,v in notes.items()))
    p=A.compose_prompt(slug,h,q,{},False)
    a=p.index("## The six angle reports\n"); b=p.index("## Approved programs")
    p=p[:a]+research+"\n\n"+p[b:]
    p=p.replace("Six research agents each researched one angle for this question (below). Read them and the rival pages ChatGPT cited.",
                "Three research agents researched the six angles A-F for this question and a report writer synthesised their notes (below). Read the report, the notes and the rival pages ChatGPT cited.")
    p+="\n\n"+cluster_rules(cid)
    comp=A.claude(p,slots=A.WRITE_SLOTS,label=f"compose-{slug}"[:60],engine="claude"); A.jsave(d/'compose.json',comp)
    if comp.get('status')!='ok': return {"slug":slug,"status":comp.get('status'),"reason":str(comp.get('reason'))[:300]}
    ver=A.claude(A.verify_prompt({k:v for k,v in comp.items() if k!='_meta'}),slots=A.WRITE_SLOTS,tier="judge",label=f"verify-{slug}"[:60],engine="claude")
    A.jsave(d/'verify.json',ver)
    if not ver.get('draft'): return {"slug":slug,"status":"error","reason":"verifier returned no draft: "+str(ver.get('reason'))[:200]}
    dr=ver['draft']
    dr.update({"status":"ok","slug":slug,"new_page":False,"searched_as":h["searched_as"],"angle":comp.get("angle"),"why_angle":comp.get("why_angle"),
               "query":q,"verified_changes":len(ver.get("changed") or []),"verified_removed":len(ver.get("removed") or []),
               "pilot":"rework-pilot-2026-12-30","research":f"growth/pageflow/rework-pilot-2026-12-30/reports/{title}.md"})
    A.jsave(d/'draft.json',dr)
    return {"slug":slug,"status":"drafted","angle":dr["angle"],"title":(dr.get("page") or {}).get("title"),"changed":dr["verified_changes"],"removed":dr["verified_removed"],
            "models":[(comp.get('_meta') or {}).get('model'),(ver.get('_meta') or {}).get('model')]}
_sh=A.sh
def BUILDLOG(*cmd,**kw):
    r=_sh(*cmd,**kw)
    if any('src/build.py' in str(c) for c in cmd) and r.returncode: open('/private/tmp/claude-501/s/449021717577/scratchpad/an/buildfail.log','w').write((r.stdout or '')+'\n=====STDERR\n'+(r.stderr or ''))
    return r
A.sh=BUILDLOG
if sys.argv[1]=='draft': print(json.dumps(draft(sys.argv[2],sys.argv[3]),ensure_ascii=False))
elif sys.argv[1]=='apply':
    s=sys.argv[2]; A.REWORK.add(s); D._REG[s]={"cid":rows[s]['cluster']}; print(json.dumps(A.apply(s,local=True),ensure_ascii=False)[:1500])
