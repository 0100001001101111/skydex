"""Calibration: (a) the same test for made-up times of the dips (whole pattern moved by 0.6 to 30 days): how often does a period look as good or as bad by chance? (b) a dip of the TESS shape planted at the predicted times: what comes out if the period is true?  python cal.py  -> cal.csv"""
import numpy as np,pandas as pd,test as q
from multiprocessing import Pool
E=pd.read_csv('entry/periods.csv').period_d.values; NS=[int(round(1051.447/p)) for p in E]
out,sw,sn=q.wasp(); P=q.prep(out,sw,sn); depth=q.D*.98; S=[s for s in np.random.default_rng(3).uniform(-30,30,400) if abs(s)>.6]
def moved(n,s,planted=False):
    # move the light instead of the prediction, so that the test itself is unchanged
    Q=[(t+s,v,I,a+s,b+s) for t,v,I,a,b in P]
    if planted:
        g=q.G[np.random.default_rng(int(abs(s)*1e4)).choice(len(q.G),p=q.W)]; p=(g-q.T1)/n
        Q=[(t,v+q.trap((t-q.T1-np.round((t-q.T1)/p)*p)*24,depth,q.A,q.B),I,a,b) for t,v,I,a,b in Q]
    return q.odds(Q,n,depth)
def job(n):
    r=q.odds(P,n,depth); a=[moved(n,s) for s in S]; b=[moved(n,s,True) for s in S[:200]]; return n,r,a,b
def star_with_dip(n):       # planted in the real light at the real times
    o=[]
    for k in range(0,len(q.G),4):
        p=(q.G[k]-q.T1)/n; o.append((q.W[k],q.odds([(t,v+q.trap((t-q.T1-np.round((t-q.T1)/p)*p)*24,depth,q.A,q.B),I,a,b) for t,v,I,a,b in P],n,depth)))
    o=np.array(o); return n,np.average(o[:,1],weights=o[:,0])
if __name__=='__main__':
    with Pool(9) as pool: R=pool.map(job,NS,chunksize=1); H=dict(pool.map(star_with_dip,NS))
    L=[]
    for n,r,a,b in R:
        a=np.array(a); b=np.array(b); u=np.abs(a)>.3
        L.append((n,1051.457/n,r,H[n],(a>=r).mean() if r>0 else np.nan,(b<=r).mean() if r<0 else np.nan,(a<=-3).mean(),(b<=-3).mean(),(a>=3).mean()))
    d=pd.DataFrame(L,columns='n,period_d,ln_odds,ln_odds_if_dip_planted_here,no_dip_as_good,true_dip_as_bad,no_dip_below_-3,true_dip_below_-3,no_dip_above_3'.split(',')); d.to_csv('cal.csv',index=False,float_format='%.3f'); print(d.round(3).to_string())
