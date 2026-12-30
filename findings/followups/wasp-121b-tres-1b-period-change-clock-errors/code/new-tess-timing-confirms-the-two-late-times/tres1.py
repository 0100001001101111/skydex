"""TrES-1 b: my TESS times with early times on either clock"""
import csv,numpy as np
from pred import tess,line,leap,DAY
E,T,s,S=tess('TrES-1'); at,N,rej,c2,sc,p,C,P0=line(E,T,s); K=2/1e6/P0*365.25*DAY*1e3
print('TESS alone: %d transits, chi2 %.1f'%(N,c2)); a=line(E,T,s,2); print('  rate %.1f +- %.1f ms/yr'%(a[5][2]*K,a[6][2,2]**.5*K*a[4]))
R=list(csv.DictReader(open('ent/kutluay2026_tres1_times.csv'))); ep=lambda t:round((t-at(0)[0])/P0)
g={'late':[],'old':[],'theirs':[]}
for r in R:
    t=float(r['t_mid']); u=float(r['err_d']); src=r['source']
    k='old' if any(q in src for q in('2004ApJ','2005ApJ','2007ApJ...657','2007PASJ','2007AJ')) else 'late' if '2009A' in src or '2009IAUS' in src else 'theirs'
    g[k].append((ep(t),t,u,src))
def fit(sets,fl=15,extra=None,lab=''):
    EE=np.concatenate([x[0] for x in sets]); TT=np.concatenate([x[1] for x in sets]); ss=np.concatenate([x[2] for x in sets]); X=np.concatenate([np.full(len(x[0]),i) for i,x in enumerate(sets)])
    x=EE/1e3; y=TT-at(0)[0]-EE*P0; A=np.vander(x,3,increasing=True)
    if extra is not None: A=np.column_stack([A,X==extra])
    k=np.ones(len(x),bool)
    for _ in range(4):
        w=k/ss**2; C=np.linalg.inv((A*w[:,None]).T@A); p=C@((A*w[:,None]).T@y); r=(y-A@p)/ss; k=abs(r)<4*max(1,1.4826*np.median(abs(r)))
    L=np.delete(A,2,1); w=k/ss**2; pl=np.linalg.solve((L*w[:,None]).T@L,(L*w[:,None]).T@y); cl=(((y-L@pl)/ss)[k]**2).sum(); cq=(r[k]**2).sum(); n=k.sum(); f=max(1,(cq/(n-A.shape[1]))**.5)
    print('  %-62s n %3d (%d cut) scatter %.2f  rate %+6.1f +- %4.1f ms/yr  dBIC(rescaled) %+.1f'%(lab,n,(~k).sum(),f,p[2]*K,C[2,2]**.5*K*f,(cl-cq)/f**2-np.log(n))+('' if extra is None else '  offset %+.0f +- %.0f s'%(p[3]*DAY,C[3,3]**.5*DAY*f)))
def pk(k,fl,sh=0):
    q=g[k]; return np.array([x[0] for x in q]),np.array([x[1]+(leap(x[1])/DAY if sh else 0) for x in q]),np.array([np.hypot(x[2],fl/DAY) for x in q])
me=(E,T,s)
def uniq(k,fl,sh):
    a=pk(k,fl,sh); have=set(pk('late',fl)[0]); m=np.array([e not in have for e in a[0]]); return tuple(x[m] for x in a)
print('disputed times: %d, of which %d are of transits not in the converted list'%(len(g['old']),len(uniq('old',0,0)[0])))
for fl in (0,15,30):
    print('extra error on every published time: %d s'%fl)
    for nm,t in (('my TESS',[me]),('Kutluay TESS',[pk('theirs',0)])):
        fit(t+[pk('late',fl)],lab=nm+' + converted 2004-08 times')
        fit(t+[pk('old',fl)],lab=nm+' + disputed as listed'); fit(t+[pk('old',fl,1)],lab=nm+' + disputed moved to TDB')
        fit(t+[pk('late',fl),uniq('old',fl,1)],lab=nm+' + converted + disputed moved (each transit once)')
        fit(t+[pk('late',fl),pk('old',fl)],extra=2,lab=nm+' + both, free clock offset')
at2=line(E,T,s)[0]
for k in ('late','old','theirs'):
    e,t,u=pk(k,15); d=np.array([(b-at2(a)[0])*DAY for a,b in zip(e,t)]); w=1/u**2; print(k,len(e),'mean minus TESS line %.0f s, own error %.0f, TESS line error %.0f'%((d*w).sum()/w.sum(),w.sum()**-.5*DAY,at2(int(np.average(e,weights=w)))[1]*DAY))
