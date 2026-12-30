"""The seven smaller cases: published time minus a line through TESS plus every other published time of that planet (flagged time left out)"""
import csv,numpy as np
from pred import tess,line,leap,DAY
IW=list(csv.DictReader(open('iw4.csv')))
F={'HAT-P-16':['2010ApJ'],'HAT-P-25':['2012ApJ'],'HAT-P-29':['2011ApJ'],'HAT-P-35':['2012AJ'],'HAT-P-38':['2012PASJ'],'WASP-72':['2013A&A']}
num=den=0; Z={}
for n,ks in F.items():
    E,T,s,S=tess(n); at=line(E,T,s)[0]; P0=line(E,T,s)[7]; key=n if n[0]=='H' else 'WASP-072'; oth=[];fl=[]
    for r in IW:
        if r['System']!=key or 'This work' in r['Reference']: continue
        t=float(r['T_mid']); u=float(r['Uncertainty (days)']); e=round((t-at(0)[0])/P0); (fl if any(k in r['Reference'] for k in ks) else oth).append((e,t,u))
    if n=='HAT-P-16': fl=[x for x in fl if abs(x[1]-2455027.59293)<1e-4]   # the only row the entry names; the paper's other two rows are left out
    o=np.array(oth).reshape(-1,3)
    for lab,EE,TT,ss in (('TESS only',E,T,s),('TESS + others',np.r_[E,o[:,0].astype(int)],np.r_[T,o[:,1]],np.r_[s,np.hypot(o[:,2],30/DAY)])):
        L=line(EE,TT,ss); f=L[0]; d=np.array([(t-f(e)[0])*DAY for e,t,u in fl]); u=np.array([x[2]*DAY for x in fl]); w=1/u**2; m=(d*w).sum()/w.sum(); q=np.hypot(w.sum()**-.5,f(fl[0][0])[1]*DAY); ex=(66 if n[0]=='W' else -66)
        print('%-9s %-14s scatter %.2f  %d flagged: %+7.1f +- %5.1f s  (clock error predicts %+d, none 0)'%(n,lab,L[4],len(fl),m,q,ex), np.round(d).astype(int) if len(d)<8 else ''); Z.setdefault(lab,[]).append((m/ex,q/66,n))
for l,v in Z.items():
    for nm,c in (('all six',v),('five HAT-P',[x for x in v if x[2][0]=='H'])):
        a=np.array([x[:2] for x in c],float); w=1/a[:,1]**2; print('%s, %s: share of the 66 s error seen = %.2f +- %.2f (1 = entry right, 0 = no clock error)'%(l,nm,(a[:,0]*w).sum()/w.sum(),w.sum()**-.5))
