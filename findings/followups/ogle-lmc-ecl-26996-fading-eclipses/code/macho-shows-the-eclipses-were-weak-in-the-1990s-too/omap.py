"""OGLE-III star map: scatter of 26996 in 2001-2008 against stars of the same brightness in the same field, and what the tilt model expects"""
import bz2,numpy as np,lc
R=[l.split() for l in bz2.open('d/lmc134.7.map.bz2','rt')]; R=[r for r in R if len(r)>=14]
i=[r for r in R if r[0]=='361'][0]; print('star 361:',i); I=np.array([float(r[7]) for r in R]); n=np.array([int(r[11]) for r in R]); s=np.array([float(r[13]) for r in R]); I0,s0,n0=float(i[7]),float(i[13]),int(i[11])
k=(np.abs(I-I0)<.1)&(n>.8*n0); print('same brightness',k.sum(),'median scatter %.4f, 90%% %.4f, 99%% %.4f; share above star 361: %.3f'%(np.median(s[k]),*np.percentile(s[k],[90,99]),(s[k]>=s0).mean()))
R0={r[0]:r for r in R}
import geo as g
rng=np.random.default_rng(1); q0=np.median(s[k])
for law in ('const','lin','quad'):
    p=np.load(f'd/geo_26996_{law}.npy')[0,1:].copy(); p[7:7+g.n0]=0; z=[]
    for _ in range(300):
        t=np.sort(rng.uniform(2100,4900,n0)); y=g.model(p,law,t,np.zeros(len(t),int))+rng.normal(0,q0,len(t)); z.append(y.std())
    print(law,'expected scatter %.4f (%.4f-%.4f)'%(np.median(z),*np.percentile(z,[2.5,97.5])))
