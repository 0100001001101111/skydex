"""Shuffled dates; sizes and brightness; next eclipses; plot."""
import numpy as np
from multiprocessing import Pool
from astropy.time import Time
import masses as M, model as m
from tess import P,T0
def shuf(k): r=np.random.default_rng(k); b=M.best(M.prep(M.UU,r.permutation(M.s0)),M.one); return b[0]-b[4]
if __name__=='__main__':
    with Pool(9) as p: v=np.array(p.map(shuf,range(200),chunksize=4))
    b=M.best(M.OO,M.one); print('gain over no motion: real dates %.0f; 200 shuffles: median %.0f, largest %.0f, as good %d'%(b[0]-b[4],np.median(v),v.max(),(v>=b[0]-b[4]).sum()))
    for dt in (0,):
        K=111.; dK=8.6; a=K*P*86400/(2*np.pi)*np.sqrt(1-M.E0**2)/695700; print('distance of the stars %.1f Suns wide (+- %.1f), radii together %.2f +- %.2f'%(a,a*dK/K,.0577*a,.0577*a*dK/K))
    d=1000/(.58991+.06306); MG=14.4154-5*np.log10(d/10); L=2*1.52**2*(6366/5772)**4
    for q in (1000/.58991,d): print('distance %.0f pc: G brightness %.2f before dust, %.2f with 0.85 mag of dust -> %.1f Suns'%(q,14.4154-5*np.log10(q/10),14.4154-5*np.log10(q/10)-.85,10**(-.4*(14.4154-5*np.log10(q/10)-.85-4.67))))
    print('two stars of radius 1.52 at 6366 K: %.1f Suns'%L)
    x=np.array([.00065,.05773,.95,.00937,-.0741,.32051,1.01059]); mm,c=m.parts(x); print('TESS light lost in full (e/s) per sector',{int(k):round(float(v)) for k,v in c.items()}); n=m.y/np.array([c[s] for s in m.sec])
    for k,o,nm in ((0,0,'short'),(1,m.OF,'long')):
        i=m.kk==k; h=(m.t[i]-o)*24; g=np.arange(-11,11.1,.5); np.savetxt('p_%s.csv'%nm,[(q,100*(1-n[i][np.abs(h-q)<.25].mean())) for q in g],delimiter=',',header='x,y',comments='',fmt='%.3f'); np.savetxt('p_m%s.csv'%nm,np.c_[g,100*(1-m.loss(g/24+o,x))],delimiter=',',header='x,y',comments='',fmt='%.3f')
        f=np.linspace(-.5,.5,4001); F=m.loss(f+o,x); u=f[F>1e-4]; print(nm,'model length %.1f h, depth %.1f%%'%(24*(u[-1]-u[0]),100*F.max()))
    tt=np.arange(0,P,.02); s=M.L.shape(T0+tt,M.EC,M.ES); print('largest separation %.0f km/s at day %.1f, other side %.0f at day %.1f'%(111*abs(s.min()),tt[s.argmin()],111*s.max(),tt[s.argmax()]))
    n0=int(np.ceil((Time('2027-01-01').jd-2457000-T0)/P))
    for k in range(n0-1,n0+4): print('short',Time(T0+k*P+2457000,format='jd').iso[:16],'long',Time(T0+k*P+11.445+2457000,format='jd').iso[:16])
