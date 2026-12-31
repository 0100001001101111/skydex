"""45 single Gaia spectra fitted at once: one free common spectrum, moved by one star (A) or by two stars (A and the brighter star of the eclipsing pair, Ba, with a share f of the light)."""
import zipfile,io,numpy as np,pandas as pd,scipy.sparse as sp
from scipy.sparse.linalg import splu
from speeds import outer,r as RV,P,T0,Po
C=299792.458; z=zipfile.ZipFile('gp/sp.bin'); D=[]
R=pd.read_csv('gp/rv.csv').set_index('transit_id')
for n in z.namelist():
    d=pd.read_csv(io.BytesIO(z.read(n))); i=int(d.transit_id[0]); w=d.wavelength.values; k=np.isfinite(d.flux)&(d.flux_error>0)&(w>847)&(w<869); y=d.flux.values.copy(); s=d.flux_error.values.copy()
    if k.sum()<500 or i not in R.index: continue
    m=np.median(y[k]); c=np.polyfit(w[k]-858,y[k],1,w=1/s[k]); q=np.polyval(c,w-858); y,s=y/q,s/q; sc=1.4826*np.median(abs(np.diff(y[k])))/np.sqrt(2)/np.median(s[k]); s=s*max(sc,.3); k&=(abs(y-1)<6*s+1)
    D.append((R.obs_time_rv[i]+2455197.5-2457000,np.log(w[k]/858.)*C,y[k],1/s[k]**2,R.rad_vel_bary_corr[i],R.radial_velocity[i],i))
D.sort(key=lambda a:a[0]); t=np.array([d[0] for d in D]); OU=outer(t); SI=np.sin(2*np.pi*(t-T0)/P); bc=np.array([d[4] for d in D]); vg=np.array([d[5] for d in D])
G=np.arange(-4500,4500,8.); NG=len(G); H=sp.diags([1,-2,1],[0,1,2],shape=(NG-2,NG)); PEN=(H.T@H)*1.
def interp(x): a=(x-G[0])/8.; i=np.clip(a.astype(int),0,NG-2); b=a-i; n=len(x); return sp.csr_matrix((np.r_[1-b,b],(np.r_[np.arange(n),np.arange(n)],np.r_[i,i+1])),shape=(n,NG))
lam=300.
def fit(vA,vB=None,f=0.,use=None,full=False):
    N=PEN*lam; b=np.zeros(NG); yy=0; M=[]
    for j,(tt,x,y,w,*_) in enumerate(D):
        if use is not None and not use[j]: continue
        A=interp(x-vA[j]); A=A if vB is None or f==0 else (1-f)*A+f*interp(x-vB[j]); W=A.multiply(w[:,None]).tocsr(); N=N+W.T@A; b+=W.T@(y-1); yy+=(w*(y-1)**2).sum(); M.append(A)
    N=(N+sp.eye(NG)*1e-3).tocsc(); T=splu(N).solve(b); c=yy-b@T; return (c,T) if full else c
if __name__=='__main__':
    print(len(D),'spectra, middle noise per point',np.median([np.median(d[3])**-.5 for d in D]).round(3)); g=np.isfinite(vg)&(vg>-140); n0=fit(0*t)
    for nm,vv in (('no shift',0*t),('+Gaia speeds',np.where(g,vg,-18)),('+Gaia - bary',np.where(g,vg,-18)-bc),('+Gaia + bary',np.where(g,vg,-18)+bc),('bary',bc),('-bary',-bc)): print(nm,'chi2 gain %.0f'%(n0-fit(vv,use=None)))
    print('points',sum(len(d[1]) for d in D),'chi2',n0)
