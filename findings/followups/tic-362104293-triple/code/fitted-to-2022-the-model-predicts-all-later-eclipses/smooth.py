"""Control: smooth curves without any physics (one polynomial for each kind of eclipse) fitted to the 50 times of the entry: blind eclipses inside the range, and 2024 from the years before"""
import numpy as np,pandas as pd
e=pd.read_csv('src/events.csv'); b=pd.read_csv('blind3.csv'); 
print('all 50 eclipses -> blind ones'); 
for d in range(1,8):
    r=[]; f=0
    for k in(0,1):
        g=e[e.secondary==k]; x=g.halfcycle/70-1; p=np.polyfit(x,g.oc_min,d); f+=((g.oc_min-np.polyval(p,x))**2).sum(); q=b[b.halfcycle%2==k]; r+=[(z.kind,z.seen-np.polyval(p,z.halfcycle/70-1)) for z in q.itertuples()]
    w=np.array([v for a,v in r if a=='whole']); a=np.array([v for _,v in r]); print('  degree %d: rms of fit %.2f, blind whole %.2f, blind all %.2f min'%(d,(f/len(e))**.5,(w**2).mean()**.5,(a**2).mean()**.5))
print('eclipses to the end of 2022 -> 2023 and 2024')
for d in range(1,6):
    r=[]; f=0; n=0
    for k in(0,1):
        g=e[(e.secondary==k)&(e.halfcycle<100)]; p=np.polyfit(g.halfcycle/70-1,g.oc_min,d); f+=((g.oc_min-np.polyval(p,g.halfcycle/70-1))**2).sum(); n+=len(g); h=e[(e.secondary==k)&(e.halfcycle>100)]; r+=list(h.oc_min-np.polyval(p,h.halfcycle/70-1))
    print('  degree %d: rms of fit %.2f, forecast error rms %.1f min'%(d,(f/n)**.5,(np.array(r)**2).mean()**.5))
