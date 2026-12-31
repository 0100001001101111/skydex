"""Outer orbit on the sky with period, shape and phase from the spectra; then masses, tilts and light shares."""
import numpy as np,sys
from red import load
from joint import kep
import orbit as O
d,nc=load('gp/ast.csv'); print('passes',len(d['y']),'ccd',nc)
T0=2457936.875; tb=d['t']*365.25; psi=d['psi']; f=np.load(sys.argv[1] if len(sys.argv)>1 else 'fit_e.npz'); p0,C=f['p'],f['cov']*4   # speed errors doubled
def lin(P,tp,e,jit=.06):
    M=2*np.pi*(tb-tp)/P; E=M+e*np.sin(M)
    for _ in range(15): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    X=np.cos(E)-e; Y=np.sqrt(1-e*e)*np.sin(E); s,c=np.sin(psi),np.cos(psi); y5=np.c_[s,c,d['f'],tb/365.25*s,tb/365.25*c]; A=np.c_[y5,X*c,X*s,Y*c,Y*s]; w=1/np.hypot(d['s'],jit); k=np.ones(len(w),bool)
    for _ in range(6): b=np.linalg.lstsq(A[k]*w[k,None],d['y'][k]*w[k],rcond=None)[0]; r=(d['y']-A@b)*w; k=abs(r)<4*max(1,1.4826*np.median(abs(r)))
    C=np.linalg.inv((A[k]*w[k,None]).T@(A[k]*w[k,None])); b5=np.linalg.lstsq(y5[k]*w[k,None],d['y'][k]*w[k],rcond=None)[0]; return b,C*max(1,(r[k]**2).mean()),(r[k]**2).sum(),(((d['y']-y5@b5)*w)[k]**2).sum(),k.sum()
def camp(TI):
    A,B,F,G=TI; wp,wm=np.arctan2(B-F,A+G),np.arctan2(-B-F,A-G); om=(wp+wm)/2; Om=(wp-wm)/2; u=(A*A+B*B+F*F+G*G)/2; v=A*G-B*F; a=np.sqrt(u+np.sqrt(max(u*u-v*v,0))); i=np.degrees(np.arccos(np.clip(v/a**2,-1,1))); return a,i,np.degrees(om)%180,np.degrees(Om)%180
e0=np.hypot(p0[4],p0[5]); b,Cb,c,c5,n=lin(p0[2],p0[3],e0); print('chi2 with orbit %.0f, without %.0f, passes %d'%(c,c5,n),'parallax %.3f +- %.3f'%(b[2],Cb[2,2]**.5)); print('size %.3f mas, tilt %.1f, omega %.1f, node %.1f (mod 180)'%camp(b[5:9]),'| omega from speeds %.1f'%(np.degrees(np.arctan2(p0[5],p0[4]))%360))
rng=np.random.default_rng(3); L=[]; KS=float(sys.argv[2]) if len(sys.argv)>2 else .3   # systematic km/s on KA and KBC
for _ in range(3000):
    p=rng.multivariate_normal(p0,C); p[0]+=rng.normal(0,KS*.5); p[1]+=rng.normal(0,KS); e=np.hypot(p[4],p[5]); b,Cb,*_=lin(p[2],p[3],e); q=rng.multivariate_normal(b,Cb); a,i,om,Om=camp(q[5:9]); si=np.sin(np.radians(i)); K=p[0]+p[1]; M=1.036149e-7*K**3*p[2]*(1-e*e)**1.5/si**3; MA=M*p[1]/K; MBC=M-MA; ei=np.hypot(p[10],p[11]); k=p[6]+p[7]; S=1.036149e-7*k**3*p[8]*(1-ei*ei)**1.5/MBC; MB=MBC*p[7]/k; MC=MBC-MB; ar=(M*(p[2]/365.25)**2)**(1/3)*q[2]; fA=a/ar+MA/M; ii=np.degrees(np.arcsin(min(1,S**(1/3)))); L.append((a,i,om,M,MA,MB,MC,ii,S>1,fA,ar,abs(i-(180-ii)),(MBC*(p[8]/365.25)**2)**(1/3)*215.03,MA/M,(om-np.degrees(np.arctan2(p[5],p[4])))%180))
L=np.array(L)
for k,nm in enumerate(('sky size mas','tilt outer','omega','M total','M A','M B','M C','tilt inner (or 180 minus it)','share sin i > 1','light share of A (photocentre with A)','outer separation mas','smallest angle between orbits','inner separation Rsun','mass share of A','omega sky minus speeds')): x=L[:,k]; print('%-40s %8.3f  %8.3f .. %8.3f'%(nm,np.median(x),*np.percentile(x,[16,84])) if 'share sin' not in nm else '%s %.3f'%(nm,x.mean()))
