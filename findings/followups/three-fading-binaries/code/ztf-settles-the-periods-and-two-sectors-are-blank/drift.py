"""MGAB-V3397: does one steady period hold over all years? Time of the wave's minimum in each season and data set"""
from base import *; P0=92.40996945/1440
D=[]; t,m,e,b,c=ztf('1854'); 
for y in range(8):
    a=1180+365.25*y; q=(t>a)&(t<a+365.25)
    if q.sum()>60: D.append(('ZTF year %d'%(2018+y),t[q],np.clip(m[q],-1.5,2.5),.02))
for s in (15,55,82):
    z=np.load(f'own_1854_s{s}.npz'); n=1.4826*np.median(np.abs(z['S'][:,0])); D.append((f'TESS {s}',z['t'],-np.clip(z['S'][:,0]/n,-5,5),0))
g=gaia('1854'); q=g[:,0]<700
D+=[('Gaia early',g[q,0],np.clip(g[q,1],-1,3),0),('Gaia late',g[~q,0],np.clip(g[~q,1],-1,3),0)]
rng=np.random.default_rng(2); R=[]
def ph(t,m,p):
    w=2*np.pi*(t-2500)/p; A=np.c_[np.ones(len(t)),np.cos(w),np.sin(w)]; c=np.linalg.lstsq(A,m,rcond=None)[0]; return np.arctan2(c[2],c[1])/2/np.pi,np.hypot(c[1],c[2])
for n,t,m,_ in D:
    f,a=ph(t,m,P0); r=np.array([(lambda i:ph(t[i],m[i],P0)[0])(rng.integers(0,len(t),len(t))) for _ in range(200)]); s=np.std((r-f+.5)%1-.5); R.append((np.median(t),f,s)); print('%-14s day %.0f n %d faintest at phase %.3f +- %.3f, half range %.2f'%(n,np.median(t),len(t),f,s,a))
R=np.array(R); n=np.arange(-60,61); best=[]
for dp in np.arange(-.0012,.0012,2e-6):
    c=R[:,1]-(R[:,0]-2500)*(1440/(P0*1440+dp)-1440/(P0*1440)); s=np.hypot(R[:,2],.01); z=np.angle((np.exp(2j*np.pi*c)/s**2).sum())/2/np.pi; best.append(((((c-z+.5)%1-.5)**2/s**2).sum(),P0*1440+dp,z))
best=np.array(best); i=best[:,0].argmin(); ok=best[:,0]<best[i,0]*(1+1/(len(R)-2)); print('one clock: period %.5f min (%.5f to %.5f), faintest at BTJD %.4f, chi2 %.1f for %d sets'%(best[i,1],best[ok,1].min(),best[ok,1].max(),2500+best[i,2]*best[i,1]/1440,best[i,0],len(R)))
far=best[np.abs(best[:,1]-best[i,1])>.0004]; print('best other solution chi2 %.0f at %.5f'%(far[:,0].min(),far[far[:,0].argmin(),1]))
# folded profile in ZTF r and g; and does a double-length cycle differ between its two halves?
t,m,e,b,c=ztf('1854'); p=best[i,1]/1440; T0=2500+best[i,2]*p
for q in ('zg','zr'):
    k=b==q; f=((t[k]-T0)/p)%2; one=[round(float(np.median(m[k][(f%1>=a)&(f%1<a+.1)])),2) for a in np.arange(0,1,.1)]; h1=np.array([np.median(m[k][(f>=a)&(f<a+.1)]) for a in np.arange(0,1,.1)]); h2=np.array([np.median(m[k][(f>=1+a)&(f<1.1+a)]) for a in np.arange(0,1,.1)]); print(q,'profile',one,'| first and second half of a doubled cycle differ by %.2f mag (rms)'%(h1-h2).std())
