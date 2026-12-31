"""Fit without the old survey (MACHO or OGLE-III), then compare with it"""
import numpy as np,geo as g,boot as b,scale as sc
from multiprocessing import Pool
old=np.array([d[0].startswith('MACHO') or d[0].startswith('OGLE-III') for d in g.D])[g.s]
def f(i):
    r=np.random.default_rng(i); st=np.load(f'd/geo_{g.N}_lin.npy')[0,1:]; st=st+r.normal(0,1,len(st))*np.r_[.01,5e-6,.4,.4,.5,.01,.05,np.zeros(g.n0),.1,.15]; h=b.fit(np.flatnonzero(~old),'lin',st); return h.cost,h.x
if __name__=='__main__':
    with Pool(9) as p: R=sorted(p.map(f,range(36)),key=lambda a:a[0])
    print(g.N,'without the old survey: cost',np.round([r[0] for r in R[:5]],1),'period %.6f'%R[0][1][1],'window first %.1f last %.1f deepest %.1f'%b.win(R[0][1],'lin'))
    good=[r[1] for r in R if r[0]<R[0][0]+2]; W=np.array([b.win(q,'lin') for q in good]); print('  fits as good (cost within 2):',len(good),'first %.1f-%.1f, deepest %.1f-%.1f'%(W[:,0].min(),W[:,0].max(),W[:,2].min(),W[:,2].max()))
    q=R[0][1]
    for lo,hi in ((-1200,0),(0,1700),(2000,3000),(3000,5000)):
        k=old&(g.t>=lo)&(g.t<hi)
        if k.sum()<20: continue
        t,y,er,s=g.t[k],g.y[k],g.er[k],g.s[k]; best=min(((sc.amp(t,y,er,s,d*g.S['P']),d) for d in np.arange(-.5,.5,.01)),key=lambda a:a[0][2])
        m=g.model(np.r_[q[:7],q[7:]],'lin',t,s)-q[7:7+g.n0][s]; m0=g.model(np.r_[q[:7],q[7:]],'const',t,s)*0
        chi=lambda z:(2*2.5**2*(np.sqrt(1+(z/er/2.5)**2)-1)).sum()
        print('  %.1f-%.1f: predicted light cost %.1f, no eclipse %.1f, full eclipse %.1f; best size over ALL shifts of the orbit %.0f+-%.0f%% at shift %+.2f of an orbit'%(1995.8+lo/365.25,1995.8+hi/365.25,chi(y-m),chi(y),chi(y-sc.shape(t,0)),100*best[0][0],100*best[0][1],best[1]))
