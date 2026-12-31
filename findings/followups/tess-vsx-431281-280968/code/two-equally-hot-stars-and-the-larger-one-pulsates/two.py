"""Both stars: profile of the two swings with the light share of the small star fixed by the eclipses; wrong clocks; planted pairs."""
import sys
from lines import *
from scipy.optimize import minimize
F=.18; V0=np.array([-15,58,129.])
def shp(o): return shape(t,T=T0+o)
def best(u,vs,fs,Y=None): r=minimize(lambda a:chi((a[0]*50,abs(a[1])*50,abs(a[2])*300),vs,fs,Y=Y),u/np.array([50,50,300]),method='Nelder-Mead',options=dict(maxiter=60,xatol=.03,fatol=.2)); return r.fun,(r.x*np.array([50,50,300]))
KS=[(a,b) for a in range(-20,121,10) for b in range(-20,161,15)]
def one(a): return best(V0,[a[0]*SI,-a[1]*SI],[1-F,F])[0]
def quick(S,Y=None):
    # fixed pattern shape, mean speed on a small grid, swings on a grid
    m=(1e9,)
    for K1 in range(-20,121,10):
        for r in(1.15,1.45):
            for g in(-25,-10,5):
                c=chi((g,58,129),[K1*S,-r*K1*S],[1-F,F],Y=Y); m=min(m,(c,K1,g,r))
    return m
def clock(o): return o,quick(shp(o))[0]
def plant(s):
    r=np.random.default_rng(s); K1,K2=(58,75) if s<60 else (0,0); vs=[K1*SI,-K2*SI]; c,q,_,_=chi(V0,vs,[1-F,F],out=True); Y=[1+sum(f*np.array(cols(d[1]-V[j],*V0)).T for f,V in zip([1-F,F],vs))@q+r.normal(0,SG[j],len(d[1])) for j,d in enumerate(D)]; return s,quick(SI,Y)[1],chi(V0,[0*t,0*t],[1-F,F],Y=Y)-quick(SI,Y)[0]
if __name__=='__main__':
    with Pool(9) as p:
        L=np.array(p.map(one,KS)); L0=L.min(); i=L.argmin(); print('best swings',KS[i],'chi2 %.1f; both at rest %.1f above; one star only %.1f above'%(L0,L[KS.index((0,-5))]-L0 if (0,-5) in KS else chi(V0,[0*t],[1.])-L0,min(chi(V0,[K*SI],[1.]) for K in range(0,100,5))-L0))
        W=np.exp(-(L-L0)/2); k1=np.array([k[0] for k in KS]); k2=np.array([k[1] for k in KS]); W/=W.sum(); print('swing 1: %.0f +- %.0f; swing 2: %.0f +- %.0f; sum %.0f +- %.0f'%tuple(v for x in(k1,k2,k1+k2) for v in((W*x).sum(),((W*x*x).sum()-(W*x).sum()**2)**.5)))
        for a in range(-20,121,20): print(a,round(min(l for l,k in zip(L,KS) if k[0]==a)-L0,1),end=' | ')
        print(); O=p.map(clock,np.arange(0,21.2,.6)); m0=O[0][1]; print('wrong clocks: chi2 against the right one',[(round(o,1),round(c-m0,1)) for o,c in O])
        P_=p.map(plant,range(90)); a=np.array([x[1:] for x in P_[:60]]); b=np.array([x[1:] for x in P_[60:]]); print('planted 58/75: found %.0f +- %.0f, gain over rest %.0f +- %.0f; planted at rest: found %.0f +- %.0f, gain %.1f, largest %.1f'%(a[:,0].mean(),a[:,0].std(),a[:,1].mean(),a[:,1].std(),b[:,0].mean(),b[:,0].std(),b[:,1].mean(),b[:,1].max())); q=quick(SI); print('real, same method:',q,'gain over rest %.1f'%(chi(V0,[0*t,0*t],[1-F,F])-q[0]))
