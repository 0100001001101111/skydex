"""Orbits and companion masses of the two dark-companion dwarfs, from positions, speeds, and both; with error ranges."""
from jf import *
from scipy.optimize import brentq
def st(q):return [q,np.r_[q[0]+.004,q[1:]],np.r_[q[0]-.004,q[1:]],np.r_[q[:3],q[3]+np.pi,q[4]+np.pi,q[5:]],np.r_[q[:5],-q[5],q[6]]]
def rng1(d,M,c,q,n):
    o=[]
    for s in(-1,1):
        f=lambda m:fit(d,M,st(q),M2=m)[0]-c-n;m=q[6]
        while f(m+s*.02)<0 and abs(m-q[6])<.6:m+=s*.02
        o.append(brentq(f,min(m,m+s*.02),max(m,m+s*.02),xtol=.001) if f(m+s*.02)>0 else np.nan)
    return o
def go(a):
    k,lab,M1,z=a;d=load(k)
    if z is not None:d['zp']=z
    if lab=='positions only':d['sv']=d['sv']*1e3
    import orbit as Ob
    P0=S[k][3];x=Ob.fit(d,starts=[(P0,e,P0*t) for e in(.03,.4) for t in np.arange(0,1,.2)]);B,Gg,A,F=x['lin'][5:9]
    s1,s2=np.arctan2(B-F,A+Gg),np.arctan2(-B-F,A-Gg);w0,O0=(s1+s2)/2,(s1-s2)/2;a0=x['a0'];ci0=np.cos(np.radians(x['inc']))
    fm=(a0/(x['plx']+d['zp']))**3/x['P']**2;m2=brentq(lambda m:m**3/(m+M1)**2-fm,.01,50)
    G=[[np.log(x['P']),x['e'],x['Tp'],w0+u,O0+v,c_,m2] for u,v in((0,0),(np.pi,np.pi),(np.pi,0),(0,np.pi)) for c_ in(ci0,-ci0)]
    c,q=fit(d,M1,G,nf=60)
    if lab!='positions only':q=noise(d,q,M1)
    else:
        for j in np.geomspace(.003,3,200):
            d['ja']=j
            if np.sum(solve(q,d,M1)[0]**2)<=len(d['y'])-12:break
    c,q=fit(d,M1,st(q));s=solve(q,d,M1);b=''
    if lab=='both':
        bs=np.arange(.7,1.31,.03);z_=[fit(d,M1,[q],beta=x)[0] for x in bs];j=np.argmin(z_);g=bs[np.array(z_)<min(z_)+9];b=f' | light/giant motion {bs[j]:.2f} ({g[0]:.2f}-{g[-1]:.2f} 3 sigma)'
    lo,hi=rng1(d,M1,c,q,1.);l3,h3=rng1(d,M1,c,q,9.)
    return f"{k} {lab:15s} star {M1:.3f} zp {d['zp']:.3f}: noise {d['ja']:.3f} mas {d['jv']:.2f} km/s chi2 {c:.0f}/{len(d['y'])+len(d['v'])} P {np.exp(q[0])*365.25:.2f} e {q[1]:.4f} tilt {np.degrees(np.arccos(abs(q[5]))):.2f} K {s[4]:.2f} parallax {s[2][4]:.3f} companion {q[6]:.3f} ({lo:.3f}-{hi:.3f}; 3 sigma {l3:.3f}-{h3:.3f})"+b
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(k,l,m,z) for k,m0 in(('kd',.634),('k2',.807)) for l,m,z in(('both',{'kd':.663,'k2':.733}[k],None),('both',m0,None),('both',m0*.93,None),('both',m0*1.07,None),('both',m0,0.),('positions only',m0,None),('positions only',m0,0.))]
    with Pool(9) as p:
        for o in p.imap(go,J):print(o,flush=True)
