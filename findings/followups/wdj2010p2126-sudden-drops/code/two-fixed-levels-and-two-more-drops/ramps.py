"""Length of every ZTF drop and recovery: straight ramp between two free levels, green (own) and red (entry table, checked against IRSA) together, outlier-resistant."""
import pandas as pd,numpy as np
g=pd.read_csv('star_g.csv')[['night','c']]; z=pd.read_csv('mine.csv'); r=z[z.band=='r'].groupby(z.mjd//1).corrected_mag.median().reset_index(); r.columns=['night','c']; X0=[g,r]
def fit(a,b,ws,sg,X0=X0,tab=False):
    X=[x[x.night.between(a,b)] for x in X0]; o=[]
    for w in ws:
        for t0 in np.arange(a+5,b-5,1. if w<40 else 4.):
            if t0+w>b-3: continue
            c=0; dp=[]
            for x in X:
                A=np.c_[np.ones(len(x)),np.clip((x.night.values-t0)/w,0,1)]; W=np.ones(len(x))
                for _ in range(4):
                    q=np.linalg.lstsq(A*W[:,None],x.c.values*W,rcond=None)[0]; e=(x.c.values-A@q)/.035; W=(1+e**2/4)**-.25
                c+=np.sum(4*np.log1p(e**2/4)); dp.append(q[1])
            if dp[0]*sg>.05 and dp[1]*sg>.05: o.append((c,t0,w,*dp))
    o=np.array(o); k=o[o[:,0].argmin()]; h=o[o[:,0]<k[0]+4]; return k,h
from datetime import date,timedelta
d=lambda m:(date(1858,11,17)+timedelta(days=int(round(m)))).isoformat()
rows=[]
for nm,a,b,ws,sg in (('drop',59400,59545,(.5,1,2,3,5,7,10,14,20,30,40),1),('drop',59800,59916,(.5,1,2,3,5,7,10,14,20,30,40),1),('drop',60045,60220,(.5,1,2,3,5,7,10,14,20,30,40),1),('drop',60395,60600,(.5,1,2,3,5,7,10,14,20,30,40),1),
  ('recovery',58570,59180,range(20,300,10),-1),('recovery',59521,59860,range(20,300,10),-1),('recovery',59895,60117,range(10,200,10),-1),('recovery',60135,60464,range(20,300,10),-1),('recovery',60470,60970,range(20,300,10),-1)):
    k,h=fit(a,b,ws,sg); rows.append((nm,k,h)); print('%-8s start %s (%s..%s) length %g d (%g-%g) change g %+.3f r %+.3f'%(nm,d(k[1]),d(h[:,1].min()),d(h[:,1].max()),k[2],h[:,2].min(),h[:,2].max(),k[3],k[4]))
# planted test: 14 d drop and 100 d recovery with the real nights and noise 0.035
rng=np.random.default_rng(5); 
for true,(a,b),sg,ws in((3,(60395,60600),1,(.5,1,2,3,5,7,10,14,20,30,40)),(60,(60395,60600),1,(.5,1,2,3,5,7,10,14,20,30,40,60,80,100)),(100,(60470,60970),-1,range(20,300,20))):
    out=[]
    for _ in range(12):
        t0=60455 if sg>0 and true<50 else (60430 if sg>0 else 60790); Y=[pd.DataFrame(dict(night=x.night,c=18+sg*A*np.clip((x.night-t0)/true,0,1)+rng.normal(0,.03,len(x)))) for x,A in zip(X0,(.16,.13))]
        out.append(fit(a,b,ws,sg,Y)[0][2])
    print('planted length',true,'-> found',sorted(out))
for b,x in zip('gr',X0): x.assign(x=2016+(x.night-57388.5)/365.25,q=lambda v:np.floor(v.night/15)).groupby('q').agg(x=('x','mean'),y=('c','median')).round(4).assign(y=lambda v:v.y).to_csv(f'b_{b}.csv',index=False)
s=pd.read_csv('b_g.csv'); s['y']=((18.374-s.y)*100).round(2); s.to_csv('p_ztf.csv',index=False)
