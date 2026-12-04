# Cleveland Fed median and trimmed-mean CPI over the article's windows.
# The Cleveland Fed publishes each month's change as an annualized rate; a window compounds the monthly changes
# after its start month (Feb-Sep = March through September, seven months). Data via FRED. My arithmetic. Run from the folder root.
import csv
def load(f):
    d = {}
    for r in csv.reader(open(f)):
        if r[0] == 'observation_date': continue
        try: d[r[0][:7]] = float(r[1])
        except ValueError: pass
    return d
def window(d, y, a, b):
    p = 1
    for m in range(a + 1, b + 1): p *= (1 + d[f'{y}-{m:02d}'] / 100) ** (1 / 12)
    return (p ** (12 / (b - a)) - 1) * 100
for name, f in [('median CPI', 'data/MEDCPIM158SFRBCLE.csv'), ('trimmed-mean CPI', 'data/TRMMEANCPIM158SFRBCLE.csv')]:
    d = load(f)
    print(f'{name:17s} Feb-Sep 2025 {window(d, 2025, 2, 9):.2f}  Feb-Sep 2026 {window(d, 2026, 2, 9):.2f}  Jul-Oct 2026 {window(d, 2026, 7, 10):.2f}')
