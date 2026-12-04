import csv
def load(p):
    d={}
    for r in csv.DictReader(open(p)):
        k=list(r.keys());v=r[k[1]]
        if v not in ('','.'): d[r[k[0]][:7]]=float(v)
    return d
P='data/'
tot=load('data/PCEPI.csv'); en=load(P+'DNRGRG3M086SBEA.csv'); enn=load(P+'DNRGRC1M027SBEA.csv'); pce=load(P+'PCE.csv')
months=sorted(tot)
def xe(a,b,mode):
    lvl=1.0; ms=[m for m in months if a<m<=b]
    for m in ms:
        prev=months[months.index(m)-1]
        s0=enn[prev]/pce[prev]; s1=enn[m]/pce[m]
        # price-deflated share: expenditure share at prev prices
        s = {'prev':s0,'cur':s1,'avg':(s0+s1)/2,'fixed':enn[a]/pce[a]}[mode]
        pt=tot[m]/tot[prev]-1; pe=en[m]/en[prev]-1
        lvl*=1+(pt-s*pe)/(1-s)
    return (lvl**(12/len(ms))-1)*100
for mode in ['prev','cur','avg','fixed']:
    print(mode, ' '.join('%s-%s %.2f'%(a,b,xe(a,b,mode)) for a,b in [('2025-02','2025-09'),('2026-02','2026-09'),('2026-07','2026-10')]))
