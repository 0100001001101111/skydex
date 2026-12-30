# least certain periods: other counts of orbits in the gaps between observing runs, scored with local curves
from full import *
N=['TOI-6652.01','TIC 453624696.93','TOI-5495.91','TIC 305518740.91','TOI-4318.01','TIC 410900260.91','TOI-5633.01']
def score(O): n,d,e=np.array(O).T; w=1/e**2; return max((d*w).sum(),0)**2/w.sum()
def one(a):
    n,s=a; c=C[n]; P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; R=data(c)
    if s not in R: return n,s,None
    t,y=R[s]; H=max(.4,2.2*dur); cad=1/48 if np.median(np.diff(t))>.015 else 1/96; run=np.r_[0,np.cumsum(np.diff(t)>60)]; z0=score(loc2(t,y,P,t0,dur,H,4,cad)); L=[]; mids=[(t[run==i].min()+t[run==i].max())/2 for i in range(run.max()+1)]
    for i in range(len(mids)):
        T=t0+round((mids[i]-t0)/P)*P
        for j in range(len(mids)):
            if i==j: continue
            m=round((mids[j]-T)/P)
            for k in range(-3,4):
                if k==0 or m+k==0: continue
                p=P*m/(m+k)
                if abs(p/P-1)<.03 and abs(p-P)*max(1,.5*np.ptp(t[run==i])/P)<.7*dur+.02:
                    O=loc2(t,y,p,T,dur,H,4,cad)
                    if O: L.append((score(O),p))
    b=max(L) if L else (0,0); return n,s,z0,b,len(L)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one,[(n,s) for n in N for s in('QLP','SPOC')]): print(r if r[2] is None else '%-18s %-4s entry chi2 gain %.0f, best other count %.0f at %.5f d (of %d)'%(r[0],r[1],r[2],r[3][0],r[3][1],r[4]))
