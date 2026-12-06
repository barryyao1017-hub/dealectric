import sys,re,html
# pull each option's description string and the variant id that follows it from BLUETTI's serialized page data
s=open(sys.argv[1]).read()
s2=s.replace('\\\\\\"','"').replace('\\"','"')
s2=s2.encode().decode('unicode_escape',errors='ignore') if False else s2
s2=re.sub(r'\\u003c','<',s2); s2=re.sub(r'\\u003e','>',s2); s2=s2.replace('\\u0026','&')
seen=set()
for m in re.finditer(r'"(<p class="CommentEditorTheme__paragraph".{0,1500}?)",(\d{14}),',s2):
    txt=re.sub(r'<[^>]+>',' ',m.group(1)); txt=re.sub(r'\s+',' ',txt).strip()
    key=(m.group(2),txt)
    if key in seen: continue
    seen.add(key); print(m.group(2),'|',txt)
for m in re.finditer(r'[^<>"]{0,120}(?:ships? from|expected to ship|Ships starting|restock)[^<>"]{0,160}',s2):
    k=m.group(0).strip()
    if k not in seen: seen.add(k); print('NOTE:',k)
