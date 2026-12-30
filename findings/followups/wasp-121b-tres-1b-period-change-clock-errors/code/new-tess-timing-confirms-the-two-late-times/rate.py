"""WASP-121 b: my TESS times against the entry's sector times, the disputed times, and the drift rate"""
import csv,numpy as np
from pred import tess,line,DAY
rng=np.random.default_rng(1)
def rate(E,T,s,extra=None):
    a=line(E,T,s,2); k=2/1e6/a[7]*365.25*DAY*1e3; return a[5][2]*k,a[6][2,2]**.5*k*a[4],a[3],a[1]
P=1.274924762
for lab,col,f in (('PDCSAP','bjd_tdb','PDCSAP'),('PDCSAP curved','bjd_tdb_curved_baseline','PDCSAP'),('SAP','bjd_tdb','SAP')):
    E,T,s,S=tess('WASP-121',col,f); at,N,rej,c2,sc,p,C,P0=line(E,T,s); r=rate(E,T,s)
    B=[]
    for _ in range(1000):
        i=rng.integers(0,len(E),len(E)); B.append(rate(E[i],T[i],s[i])[0]) if len(set(S[i]))>5 else 0
    print('%-14s %d transits chi2 %.1f  TESS-only rate %.1f +- %.1f ms/yr (bootstrap %.1f)'%(lab,N,c2,r[0],r[1],np.std(B)))
    for n,t,u in (('Dec 2013 printed',2456635.70832,.00011),('Dec 2013 database',2456635.70909,.00011),('HST 2016',2457424.88673,.000115),('HST 2018',2458191.11649,.000041),('HST 2019',2458518.77202,.000058),('JWST 2022',2459867.642602,.000034),('JWST Oct 2023 printed',2460245.020345,.000032),('JWST Oct 2023 as plotted, +89.7 s',2460245.020345+89.7/DAY,.000032)):
        e=round((t-at(0)[0])/P0); m,q=at(e); print('   %-34s %+6.1f +- %4.1f s'%(n,(t-m)*DAY,np.hypot(q,u)*DAY))
    sec=[]
    for r in csv.DictReader(open('ent/tess_sector_times.csv')):
        k=S==int(r['sector']); t0=float(r['bjd_tdb']); d=T[k]-t0-np.round((T[k]-t0)/P)*P; w=1/s[k]**2; sec.append(((d*w).sum()/w.sum()*DAY,w.sum()**-.5*DAY,k.sum()))
    print('   mine minus entry per sector (s):',' '.join('%+.1f+-%.1f(%d)'%q for q in sec))
    sp=[(2457424.88673,.000115),(2458191.11649,.000041),(2458518.77202,.000058),(2459867.642602,.000034),(2460245.020395,.000014)]
    e=np.array([round((t-at(0)[0])/P0) for t,_ in sp]); EE=np.r_[E,e]; TT=np.r_[T,[t for t,_ in sp]]; ss=np.r_[s,[np.hypot(u,5/DAY) for _,u in sp]]
    q=rate(EE,TT,ss); print('   Hubble+TESS+JWST rate %.1f +- %.1f ms/yr'%q[:2])
    for n,t in (('+ printed 2013',2456635.70832),('+ database 2013',2456635.70909)):
        q=rate(np.r_[EE,round((t-at(0)[0])/P0)],np.r_[TT,t],np.r_[ss,.00011]); print('   %s: rate %.1f +- %.1f'%(n,*q[:2]))

# control: plant drifts in the measured TESS times (scrambled residuals) and measure them again
E,T,s,S=tess('WASP-121'); at,N,rej,c2,sc,p,C,P0=line(E,T,s); z=(T-np.array([at(e)[0] for e in E]))/s; k=2/1e6/P0*365.25*DAY*1e3; e0=int(np.round(np.average(E,weights=1/s**2)))
for d in (0,13.9):
    q=[rate(E,np.array([at(e)[0] for e in E])+rng.permutation(z)*s+d/k*((E-e0)/1e3)**2,s)[0] for _ in range(1000)]; print('planted %.1f ms/yr: recovered %.1f, spread %.1f'%(d,np.mean(q),np.std(q)))
