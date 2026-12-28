"""Joint orbit of the five stars from Gaia DR4 passes and speeds, with the light left free: beta = motion of the light / motion of the star (1 = dark companion)"""
import jf,sys,numpy as np
jf.S.clear();jf.S.update({'3138':('3138415654972991488',1.273,.074,.8622),'3454':('345412574298262656',1.349,.104,1.765),'3082':('3082412751767070720',1.309,.059,1.2486),'4798':('4798783250633738496',1.344,.075,3.5335),'1874':('1874164131285937408',1.327,.097,3.2019)})
from jf import *
def prep(k,corr=True):
    d=load(k);z=d['zp']
    if not corr:d['zp']=0.
    M1,_,P=S[k][1:4];rng=np.random.default_rng(2);G=[[np.log(P),e,T*P,w,O,ci,1.4] for e,T,w,O,ci in zip(rng.uniform(.1,.5,40),rng.uniform(-.5,.5,40),rng.uniform(0,6.28,40),rng.uniform(0,6.28,40),rng.uniform(-.8,.8,40))]
    X=sorted((fit(d,M1,[g],nf=25) for g in G),key=lambda r:r[0])[:3];q=min((fit(d,M1,[x[1]],nf=200) for x in X),key=lambda r:r[0])[1]
    return d,noise(d,q,M1),z
def run(a):
    k,corr=a;d,q,z=prep(k,corr);M1=S[k][1]
    c,q=fit(d,M1,[q]);r1,r2,p,g,K=solve(q,d,M1);o=f"{k} corrected parallax {corr} passes {len(r1)} speeds {len(r2)} noise {d['ja']:.3f} mas {d['jv']:.2f} km/s bias {z:.3f} | chi2 {c:.1f} P {np.exp(q[0])*365.25:.1f} d e {q[1]:.3f} tilt {np.degrees(np.arccos(q[5])):.1f} K {K:.2f} parallax {p[4]:.3f} dark-companion mass {q[6]:.3f}"
    B=np.arange(.70,1.16,.03);C=[];M=[];w=q
    for b in B[::-1]:
        x=fit(d,M1,[w],beta=b);w=x[1];C.append(x[0]);M.append(w[6])
    C,M=np.array(C[::-1]),np.array(M[::-1]);h=np.linspace(.7,1.15,451);y=np.interp(h,B,C) if 0 else np.polyval(np.polyfit(B,C,4),h);j=y.argmin();s=h[y<y[j]+1]
    np.savez(f'five_{k}_{int(corr)}.npz',q=q,ja=d['ja'],jv=d['jv'],zp=d['zp'],B=B,C=C,M=M,c=c)
    return o+f"\n   beta {h[j]:.3f} ({s[0]:.3f} to {s[-1]:.3f}), companion there {np.interp(h[j],B,M):.2f}; dark (beta 1) costs {np.polyval(np.polyfit(B,C,4),1)-y[j]:.1f} | "+' '.join('%.2f:%.1f/%.2f'%z for z in zip(B,C-C.min(),M))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(8) as p:
        for o in p.imap(run,[(k,c) for c in(True,False) for k in S],chunksize=1):print(o,flush=True)
