"""Second star in the 24 Gaia spectra of TIC 337134552? One or two moving copies of one free line pattern, on the eclipse clock."""
import zipfile,io,sys,numpy as np,pandas as pd,scipy.sparse as sp
from scipy.sparse.linalg import splu
C=299792.458; P0,TE=0.983124,2457000.9519
z=zipfile.ZipFile('gp/sp.bin'); R=pd.read_csv('gp/rv.csv').set_index('transit_id'); D=[]
for nm in z.namelist():
    d=pd.read_csv(io.BytesIO(z.read(nm))); i=int(d.transit_id[0]); w=d.wavelength.values; k=np.isfinite(d.flux)&(d.flux_error>0)&(w>847)&(w<869)
    if k.sum()<500: print('skipped',i,k.sum()); continue
    y=d.flux.values; s=d.flux_error.values; c=np.polyfit(w[k]-858,y[k],1); q=np.polyval(c,w-858); y,s=y/q,s/q; m=np.isfinite(y)&k
    D.append((R.obs_time_rv[i]+2455197.5,np.log(w[m]/858.)*C,y[m],s[m],R.radial_velocity[i],R.radial_velocity_error[i]))
D.sort(key=lambda a:a[0]); t=np.array([d[0] for d in D]); vg=np.array([d[4] for d in D])
ST=10.; G=np.arange(-4300,4300,ST); NG=len(G); H=sp.diags([1.,-2.,1.],[0,1,2],shape=(NG-2,NG)).tocsr(); PEN=H.T@H
def interp(x): a=(x-G[0])/ST; i=np.clip(a.astype(int),0,NG-2); b=a-i; m=len(x); return sp.csr_matrix((np.r_[1-b,b],(np.r_[np.arange(m),np.arange(m)],np.r_[i,i+1])),shape=(m,NG))
QS=[np.linalg.qr(np.vander(d[1]/4500,3))[0] for d in D]; SG=np.array([np.median(d[3]) for d in D])
SI=-np.sin(2*np.pi*(t-TE)/P0)   # speed of the brighter star: approaches after its own (deeper) eclipse? sign is tested
def fit(vs,fs,Y=None,lam=60.,use=None,full=False):
    N=PEN*lam+sp.eye(NG)*.01; b=np.zeros(NG); yy=0
    for j,d in enumerate(D):
        if use is not None and not use[j]: continue
        A=sum(f*interp(d[1]-v[j]) for f,v in zip(fs,vs)).tocsr(); y=(d[2] if Y is None else Y[j])-1; Q=QS[j]; w=1/SG[j]**2; y1=y-Q@(Q.T@y); N=N+w*(A.T@A); b+=w*(A.T@y1); yy+=w*(y1@y1)
    T=splu(N.tocsc()).solve(b); c=yy-b@T; return (c,T) if full else c
if __name__=='__main__':
    print(len(D),'spectra, noise per point %.3f'%np.median(SG),'points',sum(len(d[1]) for d in D)); z0=0*t; c0=fit([z0],[1.])
    ks=np.arange(-80,81,4.); L=[c0-fit([k*SI],[1.]) for k in ks]; i=int(np.argmax(L)); a,b,c=np.polyfit(ks[i-1:i+2],L[i-1:i+2],2); K=-b/2/a; print('static chi2 %.0f; best swing %.1f gain %.1f error %.1f; opposite %.1f'%(c0,K,L[i],(1/-a)**.5,L[len(ks)-1-i]))
    ci=fit([K*SI],[1.])
    for f in (.1,.15,.2,.3): print('second star, ratio',f,[(int(k),round(ci-fit([K*SI,-k*SI],[1.,f]),1)) for k in range(-200,201,20)])
