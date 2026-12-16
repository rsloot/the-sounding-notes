# Read the latest 10-K of a company from SEC EDGAR (HTML read into memory, nothing saved) and print the paragraphs that match a keyword pattern.
# Every request carries the User-Agent "SoundingResearch research@example.com". Usage: edgar_mda.py CIK 'regex' [maxchars] [form]
import sys,json,subprocess,time,re,html
cik=int(sys.argv[1]); pat=re.compile(sys.argv[2],re.I); mx=int(sys.argv[3]) if len(sys.argv)>3 else 900; form=sys.argv[4] if len(sys.argv)>4 else '10-K'
UA='User-Agent: SoundingResearch research@example.com'
def get(u):
    r=subprocess.run(['curl','-s','-m','90','-w','\n%{http_code}','-H',UA,u],capture_output=True).stdout.decode('utf-8','replace')
    body,code=r.rsplit('\n',1); time.sleep(0.5)
    if code!='200': print('HTTP',code,u,'-- stopping'); sys.exit(1)
    return body
sub=json.loads(get(f'https://data.sec.gov/submissions/CIK{cik:010d}.json'))
r=sub['filings']['recent']
i=next(k for k,f in enumerate(r['form']) if f==form)
acc=r['accessionNumber'][i]; doc=r['primaryDocument'][i]
url=f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-','')}/{doc}"
print(sub['name'],'|',form,'filed',r['filingDate'][i],'period',r['reportDate'][i],'|',url)
t=get(url)
t=re.sub(r'(?s)<(style|script|ix:header)[^>]*>.*?</\1>','',t)
t=re.sub(r'</(p|div|tr|li|h\d)>','\n',t); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t)
paras=[' '.join(p.split()) for p in t.split('\n')]
paras=[p for p in paras if len(p)>60]
seen=set()
for n,p in enumerate(paras):
    if pat.search(p) and p not in seen:
        seen.add(p); print(f'\n[{n}]',p[:mx])
