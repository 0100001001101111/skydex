"""Speed of J1621+3946 again: calcium lines with other widths and background, noise redrawn, made-up spectra without lines and with lines at 0, 1245 and 1600 km/s."""
import numpy as np
C=299792.458; w,f,iv=np.loadtxt('spectrum.csv',delimiter=',',skiprows=1).T; k=(w>8420)&(w<8860)&(iv>0); w,f,iv=w[k],f[k],iv[k]; sg=1/np.sqrt(iv); V=np.arange(-3000,4001,10.); x=(w-8640)/220; L=(8500.36,8544.44,8664.52); R=(.45,1,.85)
def eng(deg,s,mask=True):
    B=np.vander(x,deg+1)/sg[:,None]; Q=np.linalg.qr(B)[0]; T=np.array([-sum(r*np.exp(-.5*((w-l*(1+v/C))/s)**2) for l,r in zip(L,R)) for v in V])/sg; T=T-(T@Q)@Q.T; return Q,T,np.sqrt((T*T).sum(1))
def run(F,E): Q,T,n=E; y=F/sg; y=y-Q@(Q.T@y); z=T@y/n; return z
for deg in (3,5,8):
    for s in (2.,2.6,3.5):
        E=eng(deg,s); z=run(f,E); j=z.argmax(); print('background %d width %.1f: %.0f km/s at %.1f sigma, next best elsewhere %.1f, at 1245 %.1f, at rest %.1f'%(deg,s,V[j],z[j],z[np.abs(V-V[j])>250].max(),z[np.argmin(abs(V-1245))],z[np.abs(V)<150].max()))
E=eng(5,2.6); z=run(f,E); j=z.argmax(); A=z[j]/E[2][j]; g=np.random.default_rng(1); base=f-A*(E[1][j]*sg); q=np.array([V[run(f+g.normal(0,1,len(f))*sg,E).argmax()] for _ in range(1000)]); print('noise added again: middle %.0f, 68%% %.0f to %.0f, away by more than 100 km/s in %.1f%%'%(np.median(q),*np.percentile(q,(16,84)),100*np.mean(abs(q-1600)>100)))
r=f-np.vander(x,6)@np.linalg.lstsq(np.vander(x,6)/sg[:,None],f/sg,rcond=None)[0]; m=[]
sm=lambda F:np.vander(x,6)@np.linalg.lstsq(np.vander(x,6)/sg[:,None],F/sg,rcond=None)[0]
Lm=lambda v:-A*sum(a*np.exp(-.5*((w-l*(1+v/C))/2.6)**2) for l,a in zip(L,R)); left=r-(Lm(V[j])-sm(Lm(V[j])))
for v in (None,0,1245,1600):
    o=[]
    for _ in range(1000): b=np.roll(left/sg,g.integers(20,len(w)-20))*sg; o.append(run(sm(f)+b+(Lm(v)*-1*-1 if v is not None else 0),E))
    o=np.array(o); print('made-up, lines at',v,': strongest %.1f (99%% below %.1f)'%(np.median(o.max(1)),np.percentile(o.max(1),99)),'' if v is None else 'found within 50 km/s in %.1f%%'%(100*np.mean(abs(V[o.argmax(1)]-v)<=50)))
np.savetxt('p_real.csv',np.c_[V,z][::2],delimiter=',',header='x,y',comments='',fmt='%.3f'); g=np.random.default_rng(5); z2=run(sm(f)+np.roll(left/sg,77)*sg+Lm(1245),E); np.savetxt('p_1245.csv',np.c_[V,z2][::2],delimiter=',',header='x,y',comments='',fmt='%.3f')
