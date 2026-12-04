import csv,sys
def load(p):
    d={}
    for r in csv.DictReader(open(p)):
        k=list(r.keys());v=r[k[1]]
        if v not in ('','.'): d[r[k[0]][:7]]=float(v)
    return d
def ann(s,a,b,n): return ((s[b]/s[a])**(12/n)-1)*100
F='data/';O='data/';P='data/'
for name,p in [('all less energy CPI',F+'CPILEGSL.csv'),('headline CPI',F+'CPIAUCSL.csv'),('core CPI',F+'CPILFESL.csv'),('PCE',F+'PCEPI.csv'),('core PCE',F+'PCEPILFE.csv')]:
    s=load(p)
    print(f"{name:22s} FebSep25 {ann(s,'2025-02','2025-09',7):.2f}  FebSep26 {ann(s,'2026-02','2026-09',7):.2f}  JulOct26 {ann(s,'2026-07','2026-10',3):.2f}  JulOct25 {ann(s,'2025-07','2025-10',3) if '2025-10' in s else float('nan'):.2f}  yoyOct {((s['2026-10']/s['2025-10'])-1)*100 if '2025-10' in s else float('nan'):.2f}  Oct m/m {(s['2026-10']/s['2026-09']-1)*100:.2f}")
