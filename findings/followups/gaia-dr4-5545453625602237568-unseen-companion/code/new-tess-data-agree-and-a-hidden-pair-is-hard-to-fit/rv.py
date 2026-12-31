"""Own orbit from the Gaia DR4 speeds: period search over all periods, circular and oval orbits, resampled errors, companion mass"""
import numpy as np,pandas as pd
from scipy.optimize import brentq,least_squares
d=pd.read_csv('gp/rv.csv'); d=d[d.rv_validity_flag.astype(str).str.lower().eq('true')&d.radial_velocity.notna()&(d.radial_velocity_error>0)]; t=d.obs_time_rv.values; v=d.radial_velocity.values; e=np.hypot(d.radial_velocity_error.values,3); n=len(v); w=1/e
def lin(P,v=v,h=1,t=t,w=w):
    X=[np.ones(len(t))]; 
    for k in range(1,h+1): X+=[np.cos(2*np.pi*k*t/P),np.sin(2*np.pi*k*t/P)]
    X=np.array(X).T*w[:,None]; b,*_=np.linalg.lstsq(X,v*w,rcond=None); return ((v*w-X@b)**2).sum(),b
f=np.arange(1/200,1/.2,1/(t.max()-t.min())/6); c=np.empty(len(f)); W=w**2; 
for i,q in enumerate(f):
    a,s=np.cos(2*np.pi*q*t),np.sin(2*np.pi*q*t); M=np.array([[W.sum(),(W*a).sum(),(W*s).sum()],[(W*a).sum(),(W*a*a).sum(),(W*a*s).sum()],[(W*s).sum(),(W*a*s).sum(),(W*s*s).sum()]]); y=np.array([(W*v).sum(),(W*v*a).sum(),(W*v*s).sum()]); c[i]=(W*v*v).sum()-y@np.linalg.solve(M,y)
o=np.argsort(c); best=[]; 
for i in o:
    if all(abs(f[i]-f[j])>3/(t.max()-t.min()) for j in best): best.append(i)
    if len(best)==5: break
print('speeds',n,'flat chi2 %.0f'%((v-np.average(v,weights=W))**2*W).sum(),'best periods',[(round(1/f[i],4),round(c[i])) for i in best])
P=1/f[best[0]]; from scipy.optimize import minimize_scalar; P=minimize_scalar(lambda x:lin(x)[0],bounds=(P*.9995,P*1.0005),method='bounded',options=dict(xatol=1e-7)).x; ch,b=lin(P); K=np.hypot(b[1],b[2])
rng=np.random.default_rng(1); R=[]
for _ in range(300):
    i=rng.integers(0,n,n); g=lambda x:lin(x,v[i],1,t[i],w[i]); x=minimize_scalar(lambda x:g(x)[0],bounds=(P*.9998,P*1.0002),method='bounded').x; q=g(x)[1]; R.append((x,np.hypot(q[1],q[2]),q[0]))
R=np.array(R); fm=1.0361e-7*K**3*P; ch2,b2=lin(P,h=2)
print('P %.5f +- %.5f, K %.1f +- %.1f, mean %.1f, chi2 %.0f/%d, f(m) %.3f +- %.3f; oval (2nd harmonic) chi2 %.0f, e about %.3f'%(P,R[:,0].std(),K,R[:,1].std(),b[0],ch,n-4,fm,3*fm*R[:,1].std()/K,ch2,np.hypot(b2[3],b2[4])/K))
T0=np.arctan2(b[2],b[1])/(2*np.pi)*P; print('largest speed away at BJD %.4f; star in front (mid-eclipse of companion) at %.4f'%(2455197.5+T0+P*round((t.mean()-T0)/P),2455197.5+T0+P*.25+P*round((t.mean()-T0)/P)))
for m1 in (.9,1.0,1.1,1.23,1.35):
    print('star %.2f -> companion at least %.2f'%(m1,brentq(lambda m:m**3/(m1+m)**2-fm,.01,9)),end='; ')
print(); pd.DataFrame(dict(P=[P],K=[K],T0=[2455197.5+T0+P*round((t.mean()-T0)/P)],f=[fm])).to_csv('orbit.csv',index=False)
