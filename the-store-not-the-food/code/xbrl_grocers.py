# Annual operating income and revenue for two listed grocers from SEC XBRL company-concept API (10-K, full-year durations).
# Every request carries the User-Agent "SoundingResearch research@example.com". Usage: xbrl_grocers.py OUTDIR
import sys,json,subprocess,time,datetime
out=sys.argv[1]
def get(cik,tag):
    u=f'https://data.sec.gov/api/xbrl/companyconcept/CIK{cik:010d}/us-gaap/{tag}.json'
    r=subprocess.run(['curl','-s','-m','40','-w','\n%{http_code}','-H','User-Agent: SoundingResearch research@example.com',u],capture_output=True).stdout.decode()
    body,code=r.rsplit('\n',1); time.sleep(0.4)
    if code=='404': return None
    if code!='200': print('HTTP',code,u,'-- stopping'); sys.exit(1)
    open(f'{out}/xbrl_{cik}_{tag}.json','w').write(body)
    return json.loads(body)
def fy(j):
    res={}
    for x in j['units']['USD']:
        if x.get('form')!='10-K' or 'start' not in x: continue
        d=(datetime.date.fromisoformat(x['end'])-datetime.date.fromisoformat(x['start'])).days
        if 350<=d<=380: res[x['end']]=x['val']   # later filings overwrite earlier
    return res
for name,cik in (('Kroger',56873),('Albertsons',1646972),('Publix',81061),('Sprouts',1575515),('Weis',105016),('Ingles',50493),('Grocery Outlet',1771515),('Village Super Market',103595)):
    j0=get(cik,'OperatingIncomeLoss')
    if not j0: print(name,'no OperatingIncomeLoss tag'); continue
    op=fy(j0)
    rev={}
    for tag in ('Revenues','SalesRevenueNet','RevenueFromContractWithCustomerExcludingAssessedTax','RevenueFromContractWithCustomerIncludingAssessedTax'):
        j=get(cik,tag)
        if j: 
            for k,v in fy(j).items(): rev.setdefault(k,v)
    print(name)
    for e in sorted(op):
        if e>='2019' and e in rev: print('  FY end',e,'op income $m',round(op[e]/1e6),'sales $m',round(rev[e]/1e6),'op margin %.2f%%'%(100*op[e]/rev[e]))
