"""Gaia single spectra of TIC 463343422 on the eclipse clock: one free line pattern, moved by one or two stars; swings are the only free numbers."""
import zipfile,io,sys,numpy as np,pandas as pd,scipy.sparse as sp
from scipy.sparse.linalg import splu
from ecl import kep
C=299792.458; z=zipfile.ZipFile('gp/sp.zip'); R=pd.read_csv('gp/rv.csv').set_index('transit_id'); D=[]
for nm in z.namelist():
    d=pd.read_csv(io.BytesIO(z.read(nm))); i=int(d.transit_id[0]); w=d.wavelength.values; k=np.isfinite(d.flux)&(d.flux_error>0)&(w>847)&(w<869)
    if k.sum()<500 or i not in R.index: continue
    y=d.flux.values; s=d.flux_error.values; c=np.polyfit(w[k]-858,y[k],1); q=np.polyval(c,w-858); y,s=y/q,s/q; m=np.isfinite(y)&k&(abs(y-1)<8*np.median(s[k])); D.append((R.obs_time_rv[i]+2455197.5-2457000,np.log(w[m]/858.)*C,y[m],s[m]))
D.sort(key=lambda a:a[0]); SG=np.array([np.median(d[3]) for d in D]); D=[d for d,s in zip(D,SG) if s<1.6]; SG=np.array([np.median(d[3]) for d in D]); t=np.array([d[0] for d in D])
T0,P0,h0,k0=np.loadtxt('best.csv',delimiter=',',skiprows=1)[:4]
def shape(t,T=T0,P=P0,h=h0,k=k0): e=np.hypot(h,k); w=np.arctan2(k,h); f0=np.pi/2-w; E0=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f0/2)); E=kep(E0-e*np.sin(E0)+2*np.pi*(t-T)/P,e); f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(f+w)+h
SI=shape(t); ST=15.; G=np.arange(-4500,4500,ST); NG=len(G); H=sp.diags([1.,-2.,1.],[0,1,2],shape=(NG-2,NG)).tocsr(); PEN=H.T@H
def interp(x): a=(x-G[0])/ST; i=np.clip(a.astype(int),0,NG-2); b=a-i; m=len(x); return sp.csr_matrix((np.r_[1-b,b],(np.r_[np.arange(m),np.arange(m)],np.r_[i,i+1])),shape=(m,NG))
QS=[np.linalg.qr(np.vander(d[1]/4500,3))[0] for d in D]
def fit(vs,fs,Y=None,lam=300.,use=None,full=False):
    N=PEN*lam+sp.eye(NG)*.01; b=np.zeros(NG); yy=0
    for j,d in enumerate(D):
        if use is not None and not use[j]: continue
        A=sum(f*interp(d[1]-v[j]) for f,v in zip(fs,vs)).tocsr(); y=(d[2] if Y is None else Y[j])-1; Q=QS[j]; w=1/SG[j]**2; y1=y-Q@(Q.T@y); N=N+w*(A.T@A); b+=w*(A.T@y1); yy+=w*(y1@y1)
    T=splu(N.tocsc()).solve(b); c=yy-b@T; return (c,T) if full else c
if __name__=='__main__':
    print(len(D),'spectra, noise per point',SG.round(2),'shape range %.2f %.2f'%(SI.min(),SI.max()))
    c0=fit([0*t],[1.]); npt=sum(len(d[1]) for d in D); print('points',npt,'static %.0f'%c0)
    for lam in(100.,1000.,10000.):
        c0=fit([0*t],[1.],lam=lam); ks=np.arange(-120,121,10.); L=[c0-fit([k*SI],[1.],lam=lam) for k in ks]; print('smooth',lam,[(int(k),round(l,1)) for k,l in zip(ks,L)])
    c,T=fit([0*t],[1.],full=True,lam=1000.); np.savetxt('pattern.csv',np.c_[G,T],delimiter=',',fmt='%.4f')
