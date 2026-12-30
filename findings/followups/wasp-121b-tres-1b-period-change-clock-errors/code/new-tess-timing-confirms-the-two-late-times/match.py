"""The same TESS transits as timed by Kutluay et al. (tables in the entry) and by me"""
import csv,numpy as np
from pred import tess,line,DAY
for n,f in (('TrES-1','ent/kutluay2026_tres1_times.csv'),('WASP-121','ent/kutluay2026_wasp121_tess_times.csv')):
    for col,F in (('bjd_tdb','PDCSAP'),('bjd_tdb','SAP')):
        E,T,s,S=tess(n,col,F); D=[]
        for r in csv.DictReader(open(f)):
            if r.get('source','TESS')!='TESS' or r.get('flag'): continue
            t=float(r['t_mid']); i=abs(T-t).argmin()
            if abs(T[i]-t)<.02: D.append(((t-T[i])*DAY,np.hypot(float(r['err_d']),0)*DAY,s[i]*DAY,S[i],t))
        D=np.array(D); w=1/D[:,1]**2; print(n,F,'matched',len(D),'theirs minus mine: median %+.1f s, mean %+.1f +- %.1f'%(np.median(D[:,0]),D[:,0].mean(),D[:,0].std()/len(D)**.5),' errors theirs %.0f mine %.0f'%(np.median(D[:,1]),np.median(D[:,2])))
        print('   by sector:',' '.join('%d:%+.0f(%d)'%(q,D[D[:,3]==q,0].mean(),(D[:,3]==q).sum()) for q in np.unique(D[:,3])))
# which of the two sets agrees with the space telescopes, and what a steady delay does to the TrES-1 b rate
def ks(f): 
    q=[r for r in csv.DictReader(open(f)) if r.get('source','TESS')=='TESS' and not r.get('flag')]; return np.array([float(r['t_mid']) for r in q]),np.array([float(r['err_d']) for r in q])
T,s=ks('ent/kutluay2026_wasp121_tess_times.csv'); P=1.274924762; E=np.round((T-T[0])/P).astype(int); at=line(E,T,s)[0]
e2,t2,s2,_=tess('WASP-121'); m=np.array([abs(T-x).min()<.02 for x in t2]); E2=np.round((t2-T[0])/P).astype(int)[m]; at2=line(E2,t2[m],s2[m])[0]
for nm,a in (('their',at),('my',at2)):
    o=[]
    for t,u in ((2457424.88673,.000115),(2458191.11649,.000041),(2458518.77202,.000058),(2459867.642602,.000034),(2460245.020395,.000014)):
        x,q=a(round((t-T[0])/P)); o.append(((t-x)*DAY,np.hypot(np.hypot(q,u)*DAY,5)))
    o=np.array(o); w=1/o[:,1]**2; print('WASP-121: Hubble and JWST minus the line through %s TESS times (%d transits): %s s; mean %+.1f +- %.1f'%(nm,len(T) if nm=='their' else m.sum(),' '.join('%+.0f'%x for x in o[:,0]),(o[:,0]*w).sum()/w.sum(),w.sum()**-.5))
T,s=ks('ent/kutluay2026_tres1_times.csv'); e1,t1,s1,_=tess('TrES-1'); P=3.03006977; idx=np.array([abs(t1-x).argmin() for x in T]); K=2/1e6/P*365.25*DAY*1e3
L=[(float(r['t_mid']),np.hypot(float(r['err_d']),15/DAY)) for r in csv.DictReader(open('ent/kutluay2026_tres1_times.csv')) if '2009' in r['source']]; L=np.array(L)
for nm,t,u in (('their TESS times',T,s),('my times, same transits',t1[idx],s1[idx]),('my times + 18 s',t1[idx]+18/DAY,s1[idx]),('their times - 18 s',T-18/DAY,s),('all my transits',t1,s1)):
    TT=np.r_[t,L[:,0]]; uu=np.r_[u,L[:,1]]; EE=np.round((TT-T[0])/P).astype(int); r=line(EE,TT,uu,2); print('TrES-1 converted 2004-08 times and %-26s rate %.1f +- %.1f'%(nm,r[5][2]*K,r[6][2,2]**.5*K*r[4]))
