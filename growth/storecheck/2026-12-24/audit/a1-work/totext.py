import sys,re,html
s=open(sys.argv[1]).read()
s=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
s=re.sub(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>',lambda m:f'[{m[2]}]({m[1]})',s,flags=re.S)
s=re.sub(r'</t[dh]>',' | ',s); s=re.sub(r'<(br|/p|/li|/tr|/h\d|/div|/section|li|tr)[^>]*>','\n',s)
s=html.unescape(re.sub(r'<[^>]+>','',s)); s=re.sub(r'[ \t]+',' ',s); s=re.sub(r'\n\s*\n+','\n',s); print(s)
