# mass of the pair in two ways: (1) from its eclipses, colours and distance; (2) from the Gaia orbit, corrected for the light of the pair
import json,numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import least_squares
import geo
from geo import *
Z=np.load('sed.npz'); K=Z['K5']; fT=Z['fT']; fG=Z['fG']; LT=(float(np.mean(fT)),float(np.std(fT))+.01)
import sed
TT=np.array([5000,5500,6000,7000,8000,9000,10000,11000,12000,14000,16000,18000,20000,24000,30000]); SB={b:np.array([np.log((sed.W*sed.FI[b]*sed.spec(t,'g35' if t<=26000 else 'g40')*sed.w_).sum()) for t in TT]) for b in('zg','zr','T')}
RAT={'zg':(.099,.019),'zr':(.096,.020)}; RT=(.1166,.0075)  # second eclipse over main eclipse: ZTF g, ZTF r, TESS (sec2.txt, shape.txt)
def colour(p,t1):  # the cooler second star must also give the right second eclipse in g and r
    j=np.log(max(p[5]/p[4]*(p[0]/p[1])**2,1e-6)); x=np.interp(j+np.interp(t1,TT,SB['T']),SB['T'],TT); return x,[(RT[0]*np.exp(np.interp(x,TT,SB[b])-np.interp(t1,TT,SB[b])-j)-RAT[b][0])/np.hypot(RAT[b][1],RT[1]) for b in RAT]
A0,B0=geo.a.copy(),geo.b.copy()
def go(s):
    r=np.random.default_rng(s); 
    if s: geo.a[:,1]=A0[:,1]+r.normal(size=len(A0))*np.maximum(A0[:,2],2e-4); geo.b[:,1]=B0[:,1]+r.normal(size=len(B0))*np.maximum(B0[:,2],2e-4)
    j=r.integers(len(K)) if s else len(K)//2; lt=fT[j] if s else LT[0]; t1=K[j,1]; best=None
    f=lambda p:np.r_[geo.res(p),(p[4]+p[5]-lt)/.004,colour(p,t1)[1]]
    for q0 in([.15,.15,.18,.35,.06,.06],[.13,.17,.18,.3,.06,.06],[.17,.13,.18,.2,.06,.06],[.1,.1,.1,.1,.07,.05]):
        q=least_squares(f,q0,bounds=([.01,.01,0,-.6,.01,.002],[.3,.3,.4,.6,.5,.5]),x_scale=[.02,.02,.02,.05,.02,.02])
        if best is None or q.cost<best.cost: best=q
    return j,2*best.cost,best.x
H=lambda v:'%.3g (%.3g to %.3g)'%tuple(np.percentile(v,[50,2.5,97.5]))
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(go,range(300)))
    print('light of the pair in TESS from colours %.3f +- %.3f; best fit chi2 %.0f for %d points'%(*LT,R[0][1],len(A0)+len(B0)+1),np.round(R[0][2],3)); R=R[1:]
    p=np.array([x[2] for x in R]); j=np.array([x[0] for x in R]); r1,r2,ci,es,l1,l2=p.T; e=np.hypot(C,es); rng=np.random.default_rng(1)
    d=1/(.2354374+.0084*rng.normal(size=len(j))+.01*rng.normal(size=len(j))); Rh=np.exp(K[j,4])*d*1e3*3.0857e16/6.957e8; k=r2/r1; # total disc area
    R1=Rh/np.sqrt(1+k*k); R2=k*R1; aa=Rh/np.hypot(r1,r2); M=(aa/215.03)**3/(P/365.25)**2
    print('r1',H(r1),'r2',H(r2),'tilt',H(np.degrees(np.arccos(ci))),'e',H(e),'e sin w',H(es),'surface brightness 2/1',H(l2/l1*(r1/r2)**2)); print('temperature of star 2 over star 1',H([colour(a,K[b,1])[0]/K[b,1] for a,b in zip(p,j)])); m1=e<.2; print('share of solutions with e<0.2',m1.mean(),'mass there',H(M[m1]) if m1.any() else '','mass in the others',H(M[~m1])); print('radii',H(R1),H(R2),'orbit (solar radii)',H(aa),'pair mass from eclipses and colours',H(M),'distance',H(d))
    for es0 in(.05,.1,.15,.2,.25,.3,.35,.4,.45):
        b=min((least_squares(lambda q:np.r_[geo.res([q[0],q[1],q[2],es0,q[3],q[4]]),(q[3]+q[4]-LT[0])/LT[1],colour([q[0],q[1],q[2],es0,q[3],q[4]],np.median(K[:,1]))[1]],x0,bounds=([.01,.01,0,.01,.002],[.3,.3,.4,.5,.5]),x_scale=[.02]*5) for x0 in([.15,.15,.18,.06,.06],[.13,.1,.1,.1,.01],[.12,.16,.15,.06,.05])),key=lambda z:z.cost); a_=np.median(Rh)/np.hypot(*b.x[:2]); print('   e sin w %.2f chi2 %.1f r1 %.3f r2 %.3f light %.3f %.3f pair mass %.1f'%(es0,2*b.cost,*b.x[:2],*b.x[3:],(a_/215.03)**3/(P/365.25)**2))
    # Gaia orbit
    P2=1845.19; n=len(fG); e2=.3525; pl=.2354374+.0084*rng.normal(size=n)+.01*rng.normal(size=n); a0=(.75915+.0176*rng.normal(size=n))/pl; inc=np.radians(155.94+3.54*rng.normal(size=n)); KG=10.04+1.517*rng.normal(size=n)
    for name,f in(('no light',0*fG),('with its light',fG)):
        for m1 in(1.,2.,3.,3.5):
            m2=np.full(n,4.)
            for _ in range(300): a1=a0/(1-f*(m1+m2)/m2); m2=.5*m2+.5*(a1**3/(P2/365.25)**2*(m1+m2)**2)**(1/3)
            a1=a0/(1-f*(m1+m2)/m2); Kp=2*np.pi*a1*np.sin(np.pi-inc)*1.495979e8/(P2*86400*np.sqrt(1-e2*e2)); print('Gaia orbit,',name,', giant',m1,': unseen mass',H(m2),'speed of the giant expected %.1f +- %.1f km/s (Gaia 10.0 +- 1.5)'%(Kp.mean(),Kp.std()),'orbit of the pair around the centre (au, along the line of sight)',H(a1*m1/m2*np.sin(inc)))
    fr=.38*(1-np.median(e)); print('room for each star at closest approach (Roche)',round(fr,3),'of the orbit; pair light in G',H(fG),'TESS',H(fT))
