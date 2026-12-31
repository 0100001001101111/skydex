"""Speed swing at the dip clock from Gaia's own published visit speeds (not the spectra), with shuffled clocks and planted orbits."""
import csv,numpy as np
from light import C
from ground import G
M={'352804248':1.44,'423270845':1.01,'91027771':1.41}
for T,(P,T0,L) in C.items():
    t,v,e=[],[],[]
    for r in csv.DictReader(open(f'd/EPOCH_PARAMETERS_RVS_SINGLE_{G[T][0]}.csv')):
        try: a,b,c=float(r['obs_time_rv'])-1802.5,float(r['radial_velocity']),float(r['radial_velocity_error'])
        except ValueError: continue
        if r['rv_validity_flag'].lower()=='true' and np.isfinite(a*b*c): t.append(a);v.append(b);e.append(c)
    t,v,e=map(np.array,(t,v,e))
    def K(P,T0,v):
        s=-np.sin(2*np.pi*(t-T0)/P); g=np.ones(len(t),bool)
        for _ in range(4): w=g/e**2; A=np.array([[w.sum(),(w*s).sum()],[(w*s).sum(),(w*s*s).sum()]]); p=np.linalg.solve(A,[(w*v).sum(),(w*s*v).sum()]); r=(v-p[0]-p[1]*s)/e; sd=1.4826*np.median(np.abs(r[g])); g=np.abs(r)<4*max(sd,1)
        return p[1],np.linalg.inv(A)[1,1]**.5*max(1,sd),g.sum()
    k,s,n=K(P,T0,v); rng=np.random.default_rng(1); Z=np.array([K(P,T0+x,v)[0] for x in rng.uniform(0,P,500)]); st=s
    mj=lambda k:k/.2033/(1)*1*(P/365.25)**(1/3)*M[T]**(2/3)*1/1*1 if 0 else k*1e3/28.4329*(P/365.25)**(1/3)*M[T]**(2/3)
    # planted: how large must a swing be to give a fit > 3 sigma above zero in 95%?
    ks=np.arange(.5,30,.5); det=next(q for q in ks if np.mean([K(P,T0+x,v-0-(-np.sin(2*np.pi*(t-T0-x)/P))*K(P,T0+x,v)[0]*0+(-np.sin(2*np.pi*(t-T0-x)/P))*q)[0]>3*st for x in rng.uniform(0,P,60)])>.95)
    print('%s visits %d used %d, median error %.1f km/s: swing %+.1f +- %.1f km/s; limit (max(K,0)+3 sigma) %.1f km/s = %.0f Jupiter masses; planted swings found from %.1f km/s = %.0f'%(T,len(t),n,np.median(e),k,s,max(k,0)+3*s,mj(max(k,0)+3*s),det,mj(det)))
