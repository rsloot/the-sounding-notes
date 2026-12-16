# Re-pull every figure printed in "the-store-not-the-food" and write one JSON snapshot. Usage: article_numbers.py OUT.json
# Sources: BLS, Census series read from FRED's copies (fredgraph.csv, plain curl, read into memory; nothing but the JSON is saved).
import sys,json,collections,datetime
sys.path.insert(0,'.')
from fred import get
from concurrent.futures import ThreadPoolExecutor
out=sys.argv[1]
ids={'grocer_margin':'WPU5811','supermarket_margin':'PCU445110445110','producer_food':'WPUFD4111','cpi_food_home':'CUUR0000SAF11',
     'wholesale_food_margin':'WPU5781','import_food':'IR0','retail_margin_all':'WPU58',
     'gm_grocery':'AIES4451GMAUS','sales_grocery':'AIES4451RCTUS','qfr_sales':'QFR101445USNO','qfr_opinc':'QFR104445USNO','qfr_niat':'QFR115445USNO',
     'ulc_supermarkets':'IPUHN445110U100000000','prod_supermarkets':'IPUHN445110L000000000','cpi_all':'CPIAUCNS','ahe_private':'CES0500000003'}
with ThreadPoolExecutor(6) as ex: res=list(ex.map(get,ids.values()))
D={k:dict(s or []) for k,s in zip(ids,res)}
R={'pulled':datetime.date.today().isoformat(),'series':ids,'range':{k:[min(v),max(v)] if v else None for k,v in D.items()}}
def pct(k,a,b): return round(100*(D[k][b]/D[k][a]-1),2)
def avg(k,y,ms):
    v=[D[k].get(f'{y}-{m:02d}-01') for m in ms]; v=[x for x in v if x is not None]; return sum(v)/len(v), len(v)
P={}
for k in ('grocer_margin','supermarket_margin','producer_food','cpi_food_home','wholesale_food_margin','import_food','retail_margin_all','cpi_all'):
    d=D[k]; last=max(d); mx=max(d,key=lambda m:d[m])
    P[k]={'first':min(d),'last':last,'last_level':d[last],'record_month':mx,'record_level':d[mx],
          'dec2019':d.get('2019-12-01'),'dec2022':d.get('2022-12-01'),'sep2026':d.get('2026-09-01'),'oct2026':d.get('2026-10-01'),'oct2025':d.get('2025-10-01'),'sep2025':d.get('2025-09-01'),
          'pct_dec2022_to_sep2026':pct(k,'2022-12-01','2026-09-01'),'pct_dec2022_to_oct2026':pct(k,'2022-12-01','2026-10-01') if '2026-10-01' in d else None,
          'pct_dec2019_to_oct2026':pct(k,'2019-12-01','2026-10-01') if '2026-10-01' in d else None,
          'pct_dec2019_to_dec2022':pct(k,'2019-12-01','2022-12-01'),
          'yoy_sep2026':pct(k,'2025-09-01','2026-09-01'),'yoy_oct2026':pct(k,'2025-10-01','2026-10-01') if '2025-10-01' in d and '2026-10-01' in d else None}
    a26,n26=avg(k,2026,range(1,10)); a25,n25=avg(k,2025,range(1,10))
    P[k]['jan_sep_2026_vs_2025_pct']=round(100*(a26/a25-1),2); P[k]['months_used']=[n25,n26]
R['prices']=P
# Census annual gross margin share (same survey, employer firms): gross margin / sales
gm={y[:4]:round(100*D['gm_grocery'][y]/D['sales_grocery'][y],2) for y in sorted(D['gm_grocery']) if y in D['sales_grocery']}
R['census_gross_margin_pct_of_sales']=gm
# Split of the shelf price change: (1-s)*producer + s*margin
def split(a,b,s):
    m=pct('grocer_margin',a,b); f=pct('producer_food',a,b); c=pct('cpi_food_home',a,b)
    return {'from':a,'to':b,'margin_share_used':s,'margin_pct':m,'producer_food_pct':f,'cpi_food_home_pct':c,'margin_points':round(s*m,2),'food_points':round((1-s)*f,2),'implied_shelf_pct':round(s*m+(1-s)*f,2),'margin_share_of_implied':round(100*s*m/(s*m+(1-s)*f),1),'margin_points_over_cpi':round(100*s*m/c,1)}
s22=gm['2022']/100; s19=gm['2019']/100
R['split']={'dec2022_sep2026':split('2022-12-01','2026-09-01',s22),'dec2022_oct2026':split('2022-12-01','2026-10-01',s22),'dec2019_dec2022':split('2019-12-01','2022-12-01',s19),'dec2019_sep2026':split('2019-12-01','2026-09-01',s19),
            'sm_index_dec2022_sep2026':{'supermarket_margin_pct':pct('supermarket_margin','2022-12-01','2026-09-01'),'margin_points':round(s22*pct('supermarket_margin','2022-12-01','2026-09-01'),2)}}
# QFR operating margin by year and quarter
ys=collections.defaultdict(lambda:[0,0,0,0])
for q in D['qfr_sales']:
    if q in D['qfr_opinc']:
        y=q[:4]; ys[y][0]+=D['qfr_sales'][q]; ys[y][1]+=D['qfr_opinc'][q]; ys[y][2]+=D['qfr_niat'].get(q,0); ys[y][3]+=1
R['qfr_annual']={y:{'quarters':a[3],'sales_m':a[0],'op_income_m':a[1],'op_margin_pct':round(100*a[1]/a[0],2),'after_tax_margin_pct':round(100*a[2]/a[0],2)} for y,a in sorted(ys.items())}
R['qfr_quarterly_op_margin']={q[:7]:round(100*D['qfr_opinc'][q]/D['qfr_sales'][q],2) for q in sorted(D['qfr_sales']) if q>='2022-01-01' and q in D['qfr_opinc']}
R['bls_supermarket_productivity']={k:{y[:4]:v for y,v in sorted(D[k].items()) if y>='2017'} for k in ('ulc_supermarkets','prod_supermarkets')}
R['ahe_private']={'dec2022':D['ahe_private'].get('2022-12-01'),'oct2026':D['ahe_private'].get('2026-10-01'),'pct':pct('ahe_private','2022-12-01','2026-10-01')}
json.dump(R,open(out,'w'),indent=1)
print(json.dumps({k:R[k] for k in ('range','census_gross_margin_pct_of_sales','split','qfr_annual','qfr_quarterly_op_margin','bls_supermarket_productivity','ahe_private')},indent=0)[:6000])
for k,v in P.items(): print(k,v)
