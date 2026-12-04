# Contribution of CPI components to annualized all-items CPI over matched windows.
# Data: BLS CPI-U, seasonally adjusted, monthly (via FRED). Weights: BLS relative importance, Dec 2024 / Dec 2025 (CPI-U),
# updated to the window's start month by relative price change. My arithmetic.
import csv
def load(sid):
    d={}
    for r in csv.DictReader(open(f'data/{sid}.csv')):
        k=list(r.keys());v=r[k[1]]
        if v not in ('','.'): d[r[k[0]][:7]]=float(v)
    return d
S={k:load(k) for k in ['CPIAUCSL','CUSR0000SACE','CUSR0000SEHF','CUSR0000SAF11','CUSR0000SEFV','CUSR0000SACL1E','CUSR0000SASLE','CUSR0000SAH1','CUSR0000SAM2','CUSR0000SAS4','CUSR0000SETG01','CUSR0000SETG']}
RI={'2024':{'CUSR0000SACE':3.122,'CUSR0000SEHF':3.094,'CUSR0000SAF11':8.043,'CUSR0000SEFV':5.648,'CUSR0000SACL1E':19.388,'CUSR0000SASLE':60.705,'CUSR0000SAH1':35.483,'CUSR0000SAM2':6.747,'CUSR0000SAS4':6.305,'CUSR0000SETG01':0.918,'CUSR0000SETG':1.468},
    '2025':{'CUSR0000SACE':3.120,'CUSR0000SEHF':3.262,'CUSR0000SAF11':8.325,'CUSR0000SEFV':5.373,'CUSR0000SACL1E':19.176,'CUSR0000SASLE':60.744,'CUSR0000SAH1':35.625,'CUSR0000SAM2':6.935,'CUSR0000SAS4':6.315,'CUSR0000SETG01':0.881,'CUSR0000SETG':1.485}}
A='CPIAUCSL'
def contrib(sid,a,b):
    base=str(int(a[:4])-1); dec=base+'-12'
    w=RI[base][sid]/100*(S[sid][a]/S[sid][dec])/(S[A][a]/S[A][dec])
    return w*(S[sid][b]/S[sid][a]-1), w
def run(a,b,n):
    cum=S[A][b]/S[A][a]-1; ann=((1+cum)**(12/n)-1)*100; k=ann/cum
    c={s:contrib(s,a,b)[0]*k for s in RI['2025']}
    g={'energy':c['CUSR0000SACE']+c['CUSR0000SEHF'],
       'airfares':c['CUSR0000SETG01'],'other public transport':c['CUSR0000SETG']-c['CUSR0000SETG01'],
       'food at home':c['CUSR0000SAF11'],'core goods':c['CUSR0000SACL1E'],'food away':c['CUSR0000SEFV'],
       'shelter':c['CUSR0000SAH1'],'medical services':c['CUSR0000SAM2'],'other transport services':c['CUSR0000SAS4']-c['CUSR0000SETG'],
       'other services':c['CUSR0000SASLE']-c['CUSR0000SAH1']-c['CUSR0000SAM2']-c['CUSR0000SAS4']}
    g['residual']=ann-sum(g.values())
    return ann,g
r25=run('2025-02','2025-09',7); r26=run('2026-02','2026-09',7)
print('headline ann  2025 %.2f  2026 %.2f  diff %+.2f'%(r25[0],r26[0],r26[0]-r25[0]))
for key in r25[1]: print('%-26s %6.2f %6.2f %+6.2f'%(key,r25[1][key],r26[1][key],r26[1][key]-r25[1][key]))
d=lambda ks: sum(r26[1][x]-r25[1][x] for x in ks)
print('first round (energy) %+.2f | second (fares) %+.2f | third (food home+core goods) %+.2f | everything else %+.2f | residual %+.2f'%(
 d(['energy']),d(['airfares','other public transport']),d(['food at home','core goods']),d(['food away','shelter','medical services','other transport services','other services']),d(['residual'])))
def ownann(sid,a,b,n): return ((S[sid][b]/S[sid][a])**(12/n)-1)*100
for sid,nm in [('CUSR0000SAM2','medical svcs'),('CUSR0000SASLE','services less energy'),('CUSR0000SACL1E','core goods'),('CUSR0000SAF11','food at home'),('CUSR0000SETG01','airfares')]:
    print(nm,'FebSep25 %.2f FebSep26 %.2f JulOct26 %.2f'%(ownann(sid,'2025-02','2025-09',7),ownann(sid,'2026-02','2026-09',7),ownann(sid,'2026-07','2026-10',3)))
