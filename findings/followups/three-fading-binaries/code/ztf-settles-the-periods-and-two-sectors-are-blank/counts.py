"""Periods within 1 minute of the clock at which all faint readings fall into one 20-minute window, grouped into cycle counts"""
from joint import *; import json
for k in ('9893','5185'):
    p0=json.load(open(f'fit_{k}.json'))['p']; D=load(k); t=np.concatenate([d[1] for d in D]); F=np.concatenate([d[2] for d in D]); tl=t[F<.7]; ok=[p for p in np.arange(p0-1,p0+1,2e-5) if np.ptp(dt(tl,p/1440,tl[0]))<20]
    g=np.split(np.array(ok),np.where(np.diff(ok)>1e-3)[0]+1); print(k,'faint readings',len(tl),'groups of periods:',[(round(float(x[0]),4),round(float(x[-1]),4)) for x in g])
