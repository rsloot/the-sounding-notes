# Search FRED's public search page (plain curl) and print series IDs and titles. Usage: fsearch.py "query" [max]
import sys,re,html,subprocess,urllib.parse
q=sys.argv[1]; mx=int(sys.argv[2]) if len(sys.argv)>2 else 25
t=subprocess.run(['curl','-sL','-m','40','https://fred.stlouisfed.org/searchresults/?st='+urllib.parse.quote_plus(q)],capture_output=True).stdout.decode('utf-8','replace')
seen=set(); n=0
for m in re.finditer(r'href="/series/([A-Z0-9_]+)"[^>]*>(.*?)</a>',t,re.S):
    title=' '.join(html.unescape(re.sub(r'<[^>]+>','',m.group(2))).split())
    if m.group(1) in seen: continue
    seen.add(m.group(1)); n+=1
    print(m.group(1),'|',title[:160])
    if n>=mx: break
