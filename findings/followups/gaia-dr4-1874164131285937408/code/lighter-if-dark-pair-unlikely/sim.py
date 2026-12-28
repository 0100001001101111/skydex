"""Planted orbits at the real times and errors: how well is beta recovered, and how often does a dark companion look as bright as the real one?"""
from pairs import *
def mk(a):
    k,bt,seed=a;d,q,c=rest(k);M1=S[k][1];rng=np.random.default_rng(seed);q=fit(d,M1,[q],beta=bt)[1];o,rv,K=model(q,d,M1,bt);_,_,p,g,_=solve(q,d,M1,bt);S_,C_=np.sin(d['psi']),np.cos(d['psi'])
    d['y']=np.array([S_,C_,S_*d['t'],C_*d['t'],d['f']+o]).T@p+o*d['zp']+rng.normal(size=len(d['y']))*np.hypot(d['s'],d['ja']);d['v']=rv+g+rng.normal(size=len(rv))*np.hypot(d['sv'],d['jv'])
    B=np.arange(.76,1.25,.04);C=[];w=q
    for b in B:x=fit(d,M1,[w],beta=b,nf=40);w=x[1];C.append(x[0])
    h=np.linspace(.76,1.24,481);y=np.polyval(np.polyfit(B,C,4),h);j=y.argmin();return k,bt,h[j],np.polyval(np.polyfit(B,C,4),1)-y[j]
if __name__=='__main__':
    from multiprocessing import Pool
    N=120;T={'3082':(1.,.93,.90),'1874':(1.,.925,.87),'3454':(1.,.93)}
    with Pool(8) as p:X=p.map(mk,[(k,b,s) for k in T for b in T[k] for s in range(N)],chunksize=4)
    for k in T:
        for b in T[k]:
            x=np.array([r[2:] for r in X if r[0]==k and r[1]==b]);print(k,'planted beta',b,'recovered %.3f +- %.3f'%(x[:,0].mean(),x[:,0].std()),'| dark ruled out by >=2.5: %.0f%%, >=5.4: %.1f%%'%(100*np.mean((x[:,1]>=2.5)&(x[:,0]<1)),100*np.mean((x[:,1]>=5.4)&(x[:,0]<1))),'| beta<=0.928: %.1f%%, beta>=0.925: %.1f%%'%(100*np.mean(x[:,0]<=.928),100*np.mean(x[:,0]>=.925)))
