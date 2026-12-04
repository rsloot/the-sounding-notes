# The two alternative breakdowns of the Feb-Sep acceleration in headline CPI, as rerun by the fact-check.
# Same method as decomp.py, with weights updated by not-seasonally-adjusted indexes:
#   hybrid: changes from seasonally adjusted indexes (data/*.csv, via FRED);
#   nsa:    changes from not-seasonally-adjusted indexes too (data/bls_nsa.json, BLS API v1). This one adds up exactly.
# Weights: BLS relative importance, December 2024 / December 2025 (CPI-U). My arithmetic. Run from the folder root.
import csv, json
def load(sid):
    d = {}
    for r in csv.DictReader(open(f'data/{sid}.csv')):
        k = list(r.keys()); v = r[k[1]]
        if v not in ('', '.'): d[r[k[0]][:7]] = float(v)
    return d
NSA = {}
for s in json.load(open('data/bls_nsa.json'))['Results']['series']:
    NSA[s['seriesID'][8:]] = {f"{r['year']}-{r['period'][1:]}": float(r['value']) for r in s['data']
                              if r['period'].startswith('M') and r['period'] != 'M13' and r['value'] not in ('-', '')}
C = ['SACE', 'SEHF', 'SAF11', 'SEFV', 'SACL1E', 'SASLE', 'SAH1', 'SAM2', 'SAS4', 'SETG01', 'SETG']
SA = {c: load('CUSR0000' + c) for c in C}; SA['SA0'] = load('CPIAUCSL')
RI = {'2024': dict(SACE=3.122, SEHF=3.094, SAF11=8.043, SEFV=5.648, SACL1E=19.388, SASLE=60.705, SAH1=35.483, SAM2=6.747, SAS4=6.305, SETG01=0.918, SETG=1.468),
      '2025': dict(SACE=3.120, SEHF=3.262, SAF11=8.325, SEFV=5.373, SACL1E=19.176, SASLE=60.744, SAH1=35.625, SAM2=6.935, SAS4=6.315, SETG01=0.881, SETG=1.485)}
def run(method, a, b, n):
    chg = SA if method == 'hybrid' else NSA
    dec = f'{int(a[:4]) - 1}-12'; ri = RI[str(int(a[:4]) - 1)]
    cum = chg['SA0'][b] / chg['SA0'][a] - 1; ann = ((1 + cum) ** (12 / n) - 1) * 100; k = ann / cum
    c = {s: ri[s] / 100 * (NSA[s][a] / NSA[s][dec]) / (NSA['SA0'][a] / NSA['SA0'][dec]) * (chg[s][b] / chg[s][a] - 1) * k for s in C}
    g = {'energy': c['SACE'] + c['SEHF'], 'airline fares': c['SETG01'], 'other public transportation': c['SETG'] - c['SETG01'],
         'groceries and goods': c['SAF11'] + c['SACL1E'], 'everything else': c['SASLE'] - c['SETG'] + c['SEFV']}
    g['not explained'] = ann - sum(g.values())
    return ann, g
for m in ['hybrid', 'nsa']:
    r26, g26 = run(m, '2026-02', '2026-09', 7); r25, g25 = run(m, '2025-02', '2025-09', 7)
    print(f'{m}: all items {r26:.3f} vs {r25:.3f}, acceleration {r26 - r25:.3f}')
    for k in g26: print(f'   {k:28s} {g26[k] - g25[k]:+.3f}')
    print(f'   energy + airline fares less acceleration: {g26["energy"] - g25["energy"] + g26["airline fares"] - g25["airline fares"] - (r26 - r25):+.3f}')
