"""Dip length with a robust fit, each dip with its own level and slope; own light and the entry's light."""
import sys,csv,numpy as np
from collections import defaultdict
from light import C,ph,shape,star
from scipy.optimize import least_squares
T=sys.argv[1]; P,T0,L,D=star(T); own={d[0]:(d[1],d[2],np.full(len(d[1]),d[3])) for d in D}; E=defaultdict(list)
for r in csv.DictReader(open('entry/lightcurves.csv')):
    if r['tic']==T: E[int(r['tess_sector'])].append((float(r['bjd_tdb_minus_2457000']),float(r['relative_brightness']),float(r['error'])))
E={s:tuple(np.array(v).T) for s,v in E.items()}
def dips(S):
    o=[]
    for s,(t,y,e) in S.items():
        p=ph(t,P,T0)*24; n=np.round((t-T0)/P).astype(int)
        for m in np.unique(n):
            k=(n==m)&(np.abs(p)<2.2*L); i=k&(np.abs(p)<.5*L)
            if i.sum()<.75*2*L or (k&(p<-.6*L)).sum()<L or (k&(p>.6*L)).sum()<L: continue
            sd=1.4826*np.median(np.abs(np.diff(y[k])))/2**.5; o.append((s,m,p[k],y[k]-1,max(sd,np.median(e[k])*.7)))
    sd=np.median([d[4] for d in o]); return [d for d in o if d[4]<2*sd]
def fit(Q,b,f):
    def res(x):
        r=[]
        for s,m,p,y,e in Q:
            z=y-shape(p-x[0],x[1],b,x[2]); A=np.c_[np.ones(len(p)),p]; g=np.ones(len(p))
            for _ in range(4): c=np.linalg.lstsq(A*g[:,None],z*g,rcond=None)[0]; q=(z-A@c)/e; g=1/np.sqrt(1+(q/3)**2)
            r.append(q)
        return np.concatenate(r)
    return least_squares(res,[0,f,L],x_scale=[.1,.01,.3],loss='soft_l1',f_scale=2)
for nm,S in (('own light',own),('entry light',E)):
    Q=dips(S); k0={'352804248':.057,'423270845':.111,'91027771':.075}[T]; B=(.05,.3,.5,.65,.75,.85); R=[fit(Q,b,k0) for b in B]; c0=min(r.cost for r in R)
    print(T,nm,'dips',len(Q)); rng=np.random.default_rng(1)
    for b,r in zip(B,R):
        k=r.x[1]; aR=np.sqrt((1+k)**2-b*b*(1-np.sin(np.pi*r.x[2]/24/P)**2))/np.sin(np.pi*r.x[2]/24/P); print('  b %.2f cost +%.1f depth(k2) %.3f%% length %.2f h density %.3f Sun shift %+.2f h'%(b,r.cost-c0,100*k*k,r.x[2],aR**3/P**2*.01342,r.x[0]))
    J=[]
    for _ in range(40): q=[Q[i] for i in rng.integers(0,len(Q),len(Q))]; x=fit(q,.3,k0).x; J.append((x[2],100*x[1]**2))
    J=np.array(J); print('  redrawn dips (b 0.3): length %.2f +- %.2f h, depth %.3f +- %.3f%%'%(J[:,0].mean(),J[:,0].std(),J[:,1].mean(),J[:,1].std()))
