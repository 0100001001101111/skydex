"""Straight-line ephemeris from TESS alone, run back to each published time that the entry calls a clock error"""
import csv,sys,numpy as np
DAY=86400.
def leap(j): return 32.184+[l for s,l in [(2451179.5,32),(2453736.5,33),(2454832.5,34),(2456109.5,35),(2457204.5,36),(2457754.5,37)] if j>=s][-1]
def tess(n,col='bjd_tdb',f='PDCSAP'):
    r=[x for x in csv.DictReader(open('times_%s.csv'%f)) if x['planet']==n]; return np.array([int(x['epoch']) for x in r]),np.array([float(x[col]) for x in r]),np.array([float(x['err_d']) for x in r]),np.array([int(x['sector']) for x in r])
def line(E,T,s,deg=1):
    e0=int(np.round(np.average(E,weights=1/s**2))); P=np.polyfit(E,T-T[0],1)[0]; T0=T[abs(E-e0).argmin()]-(E[abs(E-e0).argmin()]-e0)*P; y=T-T0-(E-e0)*P; k=np.ones(len(E),bool)
    for _ in range(4):
        A=np.vander((E-e0)/1e3,deg+1,increasing=True); w=k/s**2; C=np.linalg.inv((A*w[:,None]).T@A); p=C@((A*w[:,None]).T@y); r=(y-A@p)/s; k=abs(r)<4*max(1,1.4826*np.median(abs(r)))
    n=k.sum(); c2=(r[k]**2).sum(); sc=max(1,(c2/max(1,n-deg-1))**.5)
    def at(e):
        v=np.array([((e-e0)/1e3)**i for i in range(deg+1)]); return T0+(e-e0)*P+v@p,sc*(v@C@v)**.5
    return at,n,len(E)-n,c2,sc,p,C,P
if __name__=='__main__':
    IW=[r for r in csv.DictReader(open('iw4.csv'))]; key=lambda n:n if not n.startswith('WASP-') else 'WASP-%03d'%int(n[5:])
    tot={}
    for n in ['WASP-121','WASP-72','HAT-P-16','HAT-P-25','HAT-P-29','HAT-P-35','HAT-P-38','TrES-1']:
        for col,f in (('bjd_tdb','PDCSAP'),('bjd_tdb_curved_baseline','PDCSAP'),('bjd_tdb','SAP')):
            try: E,T,s,S=tess(n,col,f)
            except FileNotFoundError: continue
            at,N,rej,c2,sc,p,C,P=line(E,T,s); print('\n%s %s %s: %d transits (%d dropped), scatter factor %.2f, median error %.0f s'%(n,f,col[8:],N,rej,sc,np.median(s)*DAY))
            if f!='PDCSAP' or col!='bjd_tdb':
                print('   prediction shift at oldest epoch vs main: %.1f s'%((at(old)[0]-base)*DAY)); continue
            for r in IW:
                if r['System']!=key(n) or 'This work' in r['Reference']: continue
                t=float(r['T_mid']); u=float(r['Uncertainty (days)'])
                if u*DAY>150: continue
                e=int(round((t-at(0)[0])/P)); m,q=at(e)
                if (old:=e if 'old' not in dir() or n!=last else min(old,e)) is not None: last=n; base=at(old)[0]
                print('  %6d %.5f  listed-TESS %+6.1f +- %5.1f (own %4.0f, TESS %4.0f)  leap %.0f  %s'%(e,t,(t-m)*DAY,np.hypot(u,q)*DAY,u*DAY,q*DAY,leap(t),r['Reference'][:45]))
