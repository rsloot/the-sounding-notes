# Read small FRED series into memory (nothing saved). Usage: fred.py LAG ID [ID...]   (LAG=0 -> levels). Plain curl, default client.
import sys,io,csv,subprocess
from concurrent.futures import ThreadPoolExecutor
def get(sid):
    u=f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"
    t=subprocess.run(['curl','-sL','-m','40',u],capture_output=True).stdout.decode('utf-8','replace')
    if not t[:16].lower().startswith('observation_date'): return None
    out=[]
    for r in list(csv.reader(io.StringIO(t)))[1:]:
        try: out.append((r[0],float(r[1])))
        except: pass
    return out
def yoy(s,lag):
    # date-based for monthly (lag 12) and quarterly (lag 4) data, so a missing month (Oct 2025 CPI) cannot shift the comparison
    if lag in (12,4):
        d=dict(s); out=[]
        for dt,v in s:
            p=f"{int(dt[:4])-1}{dt[4:]}"
            if p in d and d[p]: out.append((dt,100*(v/d[p]-1)))
        return out
    return [(s[i][0],100*(s[i][1]/s[i-lag][1]-1)) for i in range(lag,len(s)) if s[i-lag][1]]
def show(sid,s,lag):
    if not s: return f"{sid} NA"
    if lag==0:
        mn=min(s,key=lambda x:x[1]); mx=max(s,key=lambda x:x[1])
        return f"{sid}: {s[0][0]}..{s[-1][0]} last6={[round(v,2) for _,v in s[-6:]]} min={mn[1]:.2f}@{mn[0]} max={mx[1]:.2f}@{mx[0]}"
    y=yoy(s,lag)
    if not y: return f"{sid} short"
    mn=min(y,key=lambda x:x[1]); mx=max(y,key=lambda x:x[1])
    return f"{sid}: {s[0][0]}..{s[-1][0]} last={s[-1][1]:.2f} yoy={y[-1][1]:.1f}% prev3={[round(v,1) for _,v in y[-4:-1]]} min={mn[1]:.1f}@{mn[0]} max={mx[1]:.1f}@{mx[0]}"
if __name__=="__main__":
    lag=int(sys.argv[1]); ids=sys.argv[2:]
    with ThreadPoolExecutor(6) as ex: res=list(ex.map(get,ids))
    for sid,s in zip(ids,res): print(show(sid,s,lag))
