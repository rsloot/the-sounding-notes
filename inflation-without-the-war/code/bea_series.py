# PCE excluding energy (DPXERG, Table 2.4.4U line 373) and PCE services excluding energy and housing (IA001260,
# Table 2.8.4 line 28), with an approximation of the latter excluding air transportation (DAITRG / DAITRC, average of
# prior- and current-month nominal shares). Source: BEA NipaDataM.txt flat file, vintage of November 25, 2026.
import csv
d={}
for r in csv.DictReader(open('data/bea_nipa_monthly_extract.csv')):
    d.setdefault(r['SeriesCode'],{})[r['Period']]=float(r['Value'].replace(',',''))
def ann(s,a,b,n): return ((d[s][b]/d[s][a])**(12/n)-1)*100
for s,name in [('DPCCRG','core PCE'),('DPXERG','PCE excluding energy'),('IA001260','PCE services ex energy and housing')]:
    print('%-36s Feb-Sep 2025 %.2f  Feb-Sep 2026 %.2f  Jun-Sep 2025 %.2f  Jun-Sep 2026 %.2f  Jul-Oct 2026 %.2f'%(name,ann(s,'2025M02','2025M09',7),ann(s,'2026M02','2026M09',7),ann(s,'2025M06','2025M09',3),ann(s,'2026M06','2026M09',3),ann(s,'2026M07','2026M10',3)))
ms=sorted(d['IA001260'])
def xair(a,b):
    lvl=1; sel=[m for m in ms if a<m<=b]
    for m in sel:
        p=ms[ms.index(m)-1]
        s=(d['DAITRC'][p]/d['LA001260'][p]+d['DAITRC'][m]/d['LA001260'][m])/2
        pt=d['IA001260'][m]/d['IA001260'][p]-1; pe=d['DAITRG'][m]/d['DAITRG'][p]-1
        lvl*=1+(pt-s*pe)/(1-s)
    return (lvl**(12/len(sel))-1)*100
print('PCE services ex energy, housing and air (approx.)  Feb-Sep 2025 %.2f  Feb-Sep 2026 %.2f'%(xair('2025M02','2025M09'),xair('2026M02','2026M09')))
