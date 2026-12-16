# Full-year (10-K) values of selected income-statement tags for listed grocers, from SEC XBRL companyfacts API (read into memory, not saved).
# Every request carries the User-Agent "SoundingResearch research@example.com". Usage: xbrl_facts.py
import sys,json,subprocess,time,datetime,re
want=re.compile(r'^(Revenues|SalesRevenueNet|RevenueFromContractWithCustomer.*|CostOf(Revenue|GoodsAndServicesSold|GoodsSold.*)|GrossProfit|SellingGeneralAndAdministrativeExpense|GeneralAndAdministrativeExpense|OperatingExpenses|OperatingIncomeLoss|.*Impairment.*|DepreciationDepletionAndAmortization|DepreciationAndAmortization|OperatingLeaseCost|OperatingLeasesRentExpenseNet|LaborAndRelatedExpense|.*Settlement.*Expense.*|BusinessCombinationAcquisitionRelatedCosts|RestructuringCharges|InterestExpense.*|NetIncomeLoss|LossContingency.*)$')
for name,cik in (('Kroger',56873),('Albertsons',1646972)):
    u=f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json'
    r=subprocess.run(['curl','-s','-m','90','-w','\n%{http_code}','-H','User-Agent: SoundingResearch research@example.com',u],capture_output=True).stdout.decode()
    body,code=r.rsplit('\n',1); time.sleep(0.5)
    if code!='200': print('HTTP',code,'-- stopping'); sys.exit(1)
    j=json.loads(body)['facts'].get('us-gaap',{})
    print('==',name)
    for tag in sorted(j):
        if not want.match(tag): continue
        res={}
        for x in j[tag]['units'].get('USD',[]):
            if x.get('form')!='10-K' or 'start' not in x: continue
            d=(datetime.date.fromisoformat(x['end'])-datetime.date.fromisoformat(x['start'])).days
            if 350<=d<=380 and x['end']>='2019-06': res[x['end'][:4]]=round(x['val']/1e6)
        if res and max(res)>='2024': print(f"  {tag[:60]:60}",' '.join(f"{k}:{v}" for k,v in sorted(res.items())))
