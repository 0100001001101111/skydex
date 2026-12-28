"""colour.py [--mask]: size of the double wave in BP and RP and their ratio. Run in ctl/ with --mask for the pairs with known shining companions, eclipses hidden."""
import sys,numpy as np
from fold import *
mask='--mask' in sys.argv;rng=np.random.default_rng(0)
for i in SH:
    o=N[i];t,B=load(i);ph=((t-tconj(o))/o['period'])%1;y=[B[b][0] for b in('bp','rp')];k=np.isfinite(y[0])&np.isfinite(y[1])&(abs(y[0]-y[1])<.3)
    if mask:k&=(ph%.5>.085)&(ph%.5<.415)
    p=ph[k];Y=[10**(-.4*v[k]) for v in y];A=np.c_[[np.ones(len(p))]+[g(2*np.pi*j*p) for j in((1,2) if mask else (1,2,3)) for g in(np.cos,np.sin)]].T
    def a2(j):
        o=[]
        for v in Y:
            w=np.ones(len(j))
            for _ in range(5):c=np.linalg.lstsq(A[j]*w[:,None],v[j]*w,rcond=None)[0];r=v[j]-A[j]@c;s=1.48*np.median(abs(r))+1e-6;w=1/np.sqrt(1+(r/s/2)**2)
            o.append(np.hypot(c[3],c[4])/c[0])
        return o
    d=a2(np.arange(len(p)));e=np.std([(lambda z:z[0]/z[1])(a2(rng.integers(0,len(p),len(p)))) for _ in range(300)]);print(i,'n %d A2 BP %.1f RP %.1f ppt, ratio %.3f +- %.3f'%(len(p),1e3*d[0],1e3*d[1],d[0]/d[1],e))
