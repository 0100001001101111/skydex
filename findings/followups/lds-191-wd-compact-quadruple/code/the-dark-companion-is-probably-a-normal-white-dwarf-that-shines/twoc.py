"""Two white dwarfs: free masses and temperatures; brightness and wobble together. Star 1 = the one that gives more light."""
from pairc import *
from concurrent.futures import ProcessPoolExecutor as PE
def job(s):
    g=np.random.default_rng(s); n=150000; m1=g.uniform(.2,1.25,n); m2=g.uniform(.2,1.25,n); M=m1+m2; plx=g.normal(PLX,EP,n); au=g.normal(AU,EA,n); need=au/(M**(1/3)*FP); 
    f2=m2/M-need*g.choice([1,1],n)   # share of G light of star 2 needed by the wobble (star 1 moves with the light)
    k=(f2>=0)&(f2<.5); m1,m2,plx,f2=[x[k] for x in (m1,m2,plx,f2)]; t1=g.uniform(9000,26000,len(m1)); A,a1=mags(m1,t1); 
    # temperature of star 2 from its share in G: invert on the grid
    want=A[:,0]-2.5*np.log10(np.clip(f2/(1-f2),1e-6,None)); lo,hi=np.full(len(m1),3000.),np.full(len(m1),39900.)
    IG=RG((ms,T),np.array(G)[:,:,0],bounds_error=False,fill_value=np.nan)
    for _ in range(14):
        t=(lo+hi)/2; b=IG(np.c_[m2,t]); up=(b>want)&~np.isnan(b)|(np.isnan(b)&(t<9000)); lo=np.where(up,t,lo); hi=np.where(up,hi,t)
    t2=(lo+hi)/2; Bm,a2=mags(m2,t2); F=-2.5*np.log10(10**(-.4*A)+10**(-.4*Bm)); av=abs(g.normal(0,.03,len(m1))); c=chi_light(F,5*np.log10(100/plx),av); ok=np.isfinite(c); ok&=(abs(Bm[:,0]-want)<.08)|(f2<.01); return np.c_[m1,m2,t1,t2,f2,c,a1,a2,g.uniform(size=len(m1))][ok&(c<90)]
if __name__=='__main__':
    with PE(8) as ex: R=np.vstack(list(ex.map(job,range(32))))
    np.save('twoc.npy',R); c=R[:,5]; print(len(R),'kept; best chi2 %.1f'%c.min()); 
    # weight for the trial density in temperature of star 2 is uniform in light share, stated in the text
    for nm,k in (('all',c>0),('both at least 0.45 Suns',(R[:,0]>.45)&(R[:,1]>.45)),('both at least 0.50 Suns',(R[:,0]>.5)&(R[:,1]>.5)),('star 1 below 0.45',R[:,0]<.45)):
        q=R[k]; w=np.exp(-.5*(q[:,5]-c.min())); print('%-26s best chi2 %.1f, weight %.3f'%(nm,q[:,5].min(),w.sum()/np.exp(-.5*(c-c.min())).sum())); 
        for i,n in enumerate(('star 1 mass','star 2 mass','star 1 temperature','star 2 temperature','share of G light of star 2')): print('     ',n,show(q[:,i],w))
        print('      cooling ages (Gyr)',show(10**(q[:,6]-9),w),show(10**(q[:,7]-9),w)); j=q[q[:,5].argmin()]; print('      best:',j.round(3))
