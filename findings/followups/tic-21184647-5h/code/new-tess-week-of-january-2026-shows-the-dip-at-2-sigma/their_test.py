"""The entry's own light-curve script, unchanged, on the new week; dip at the published times"""
import pandas as pd,numpy as np
from dip import *
L={s:pd.read_csv(f'theirs/light_curve_s{s:03d}.csv') for s in(7,34,44,45,46,72,1751)}
for s,d in L.items():
    t,f,e=d.bjd_tdb.values,d.flux.values,d.error.values; x=d.minutes[0]/1440; r=depth(t,f,e,T0,P0,x); ph=np.array([depth(t,f,e,T0+q*P0,P0,x)[0] for q in np.arange(.12,.89,.02)]); print(s,len(d),'points; dip %.2f+-%.2f %%'%(100*r[0],100*r[1]),'| other phases: scatter %.2f, highest %.2f'%(100*ph.std(),100*ph.max()))
