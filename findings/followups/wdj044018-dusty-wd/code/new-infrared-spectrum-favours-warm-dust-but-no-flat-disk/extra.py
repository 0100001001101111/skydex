"""Two halves of the SPHEREx data, both data sets fitted together, energy, and the brightest possible flat disk"""
import pandas as pd,numpy as np
from spec import mean,bb,r
d=pd.read_csv('sphot.csv'); d=d[(d.who=='wd')&(d.e<.4)]; print('visits',(d.mjd//60*60).value_counts().sort_index().to_dict())
for nm,a,b,st in(('1.1-1.4',1.12,1.4,.1063),('2.0-2.42',2.0,2.42,.0506),('2.4-3.85',2.42,3.85,.028),('3.85-5.05',3.85,5.05,.0152)):
    q=d[(d.lam>=a)&(d.lam<b)]; print(nm,'minus star, by visit:',[tuple(np.round((mean(g)[0]-st,mean(g)[1]),3)) for _,g in q.groupby(pd.cut(q.mjd,[0,61000,61200,62000]))])
L=np.r_[r.lam,2.149,3.353,4.603]; F=np.r_[r.rest,.0143,.0864,.1910]; E=np.r_[r.err,.0144,.0070,.0140]   # 7% allowed between WISE and the reference
h=6.626e-34;c=2.998e8;k=1.381e-23;s=5.67e-8; B=lambda l,T:2*h*(c/l/1e-6)**3/c**2/(np.exp(14387.8/(l*T))-1); Lw=5.42e-4; D=119.7*3.086e16; fw=Lw*3.828e26/(4*np.pi*D*D); best=[]
for T in range(400,1400,10): x=bb(L,T); a=(x*F/E**2).sum()/(x*x/E**2).sum(); best.append((((F-a*x)**2/E**2).sum(),T,a))
m=min(best); ok=[b[1] for b in best if b[0]<m[0]+1]; f46=m[2]*bb(4.603,m[1]); fd=f46*1e-29/B(4.603,m[1])*s*m[1]**4/np.pi; print('all data, one body: T %d (%d-%d) chi2 %.1f for %d; 11.6 micron %.2f mJy (seen 0.51 ± 0.13); dust/star light %.3f'%(m[1],min(ok),max(ok),m[0],len(L),m[2]*bb(11.56,m[1]),fd/fw))
R=.0119*6.957e8
def disk(l,Tin,Tout,Ts=8073):
    r_=lambda T:R*(2/3/np.pi)**(1/3)*(Ts/T)**(4/3); x=np.geomspace(r_(Tin),r_(Tout),400); T=(2/3/np.pi)**.25*(R/x)**.75*Ts; y=2*np.pi*x*B(l,T); return np.sum((y[1:]+y[:-1])/2*np.diff(x))/D**2*1e29
for Ti in(1200,1400,1800): print('flat opaque disk seen face on, inner edge %d K, outer 200 K: 3.35 %.3f, 4.6 %.3f, 11.6 micron %.3f mJy'%(Ti,disk(3.353,Ti,200),disk(4.603,Ti,200),disk(11.56,Ti,200)))
print('stars against CatWISE at 3.35:'); q=pd.read_csv('sphot.csv'); C=pd.read_csv('catwise.csv'); C=C[(C.w1mpro<17.7)&(C.sep>3)].reset_index(drop=True); z=[]
for w in q.who.unique():
    if w[0]=='s': g=q[(q.who==w)&(q.lam>2.9)&(q.lam<3.8)&(q.e<.4)]; m_,e_,n=mean(g); f=309.5e3*10**(-.4*C.w1mpro[int(w[1:])]); z.append((m_/f,e_/f)); print('  ',w,'%.3f ± %.3f against %.3f'%(m_,e_,f))
z=np.array([v for v in z if np.isfinite(v).all()]); w=1/z[:,1]**2; print('   mean ratio %.3f ± %.3f'%((w*z[:,0]).sum()/w.sum(),w.sum()**-.5))
