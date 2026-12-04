exec(open('code/decomp.py').read().split("r25=run")[0])
def agg(include,exclude,a,b,n):
    num=0;den=0
    for s in include: c,w=contrib(s,a,b); num+=c; den+=w
    for s in exclude: c,w=contrib(s,a,b); num-=c; den-=w
    return ((1+num/den)**(12/n)-1)*100
for a,b,n in [('2025-02','2025-09',7),('2026-02','2026-09',7),('2025-06','2025-09',3),('2026-06','2026-09',3),('2026-07','2026-10',3)]:
    print(a,b,'svc less energy %.2f | ex shelter %.2f | ex shelter & public transport %.2f | ex shelter,pub transport,medical,other transport ("other services") %.2f'%(
      agg(['CUSR0000SASLE'],[],a,b,n),agg(['CUSR0000SASLE'],['CUSR0000SAH1'],a,b,n),agg(['CUSR0000SASLE'],['CUSR0000SAH1','CUSR0000SETG'],a,b,n),
      agg(['CUSR0000SASLE'],['CUSR0000SAH1','CUSR0000SAM2','CUSR0000SAS4'],a,b,n)))
