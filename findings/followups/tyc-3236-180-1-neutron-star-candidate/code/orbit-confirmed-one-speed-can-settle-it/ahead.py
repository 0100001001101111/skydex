"""Speeds to expect: best orbit against the best orbit with a 1.38-sun white dwarf. Also writes the points of the plots."""
from jf import *
from final import st
MM={'t3236':1.42,'t8923':1.21}
for k,M in MM.items():
    d=load(k);c,q=fit(d,M,grid(k,np.random.default_rng(1)),nf=60);q=noise(d,q,M);c,q=fit(d,M,[q]);cw,qw=fit(d,M,st(q),M2=1.38);T=np.arange(2014.4,2036,.1)-2017.5
    def cur(q):
        g=solve(q,d,M)[3];return g,g+model(q,dict(d,tv=T),M)[1]
    g,a=cur(q);h,b=cur(qw);print(k,'giant',M,'companion %.2f P %.1f | 1.38 suns: P %.1f, chi2 +%.1f'%(q[6],np.exp(q[0]),np.exp(qw[0]),cw-c))
    # range of speeds allowed at 1 sigma: companion mass moved until chi2 +1
    lo=[]
    for s in(-1,1):
        m=q[6]
        for _ in range(60):
            m+=s*.005;x=fit(d,M,st(q),M2=m)
            if x[0]-c>1:break
        lo.append(cur(x[1])[1])
    for y in(2027.0,2027.5,2028,2029,2030,2031,2032):
        i=np.argmin(abs(T+2017.5-y));print(f'   {y}: best {a[i]:.1f} ({min(lo[0][i],lo[1][i]):.1f} to {max(lo[0][i],lo[1][i]):.1f}), white dwarf {b[i]:.1f}, difference {b[i]-a[i]:+.1f} km/s')
    w=lambda f,X,Y:open(f,'w').write('year,speed\n'+''.join(f'{x:.3f},{y:.3f}\n' for x,y in zip(X,Y)))
    w(f'points_{k}_speed.csv',d['tv']+2017.5,d['v']);w(f'points_{k}_best.csv',T+2017.5,a);w(f'points_{k}_wd.csv',T+2017.5,b)
