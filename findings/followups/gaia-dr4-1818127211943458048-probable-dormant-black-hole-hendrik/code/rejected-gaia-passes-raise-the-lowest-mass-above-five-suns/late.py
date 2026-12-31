"""The late jump: star minus similar stars in 3-month bins, 2023-2025, both bands; how rare is a 2025 jump that big?"""
import numpy as np
from ztfpos import *
for b in'gr':
    O=np.load(f'd/zres_{b}.npy');like=[i for i in np.unique(O[:,0]).astype(int) if i!=it and abs(P[i,4]-P[it,4])<1.5 and P[i,6]<1.2 and np.hypot(*pull[i])<15]
    def j(i,ax=2):
        k=O[:,0]==i;y,v=O[k,1],O[k,ax];a,c=v[(y>2018)&(y<2025)],v[y>=2025];return (np.median(c)-np.median(a),len(c)) if len(c)>7 and len(a)>50 else None
    S=np.array([j(i)[0] for i in like if j(i)]);t=j(it);print(b,'2025 minus 2018-24, east: star %+.1f mas (%d exposures in 2025); %d similar stars scatter %.1f, as big: %d'%(*t,len(S),1.48*np.median(abs(S-np.median(S))),(abs(S)>=abs(t[0])).sum()))
    k=(O[:,0]==it)
    for a in np.arange(2024.25,2026,.25):
        g=k&(O[:,1]>=a)&(O[:,1]<a+.25)
        if g.sum()>3: v=O[g,2];print('   %.2f %+.1f +- %.1f (%d) airmass %.2f'%(O[g,1].mean(),np.median(v),1.85*np.median(abs(v-np.median(v)))/g.sum()**.5,g.sum(),np.median(O[g,4])))
    print('last',O[k,1].max())
