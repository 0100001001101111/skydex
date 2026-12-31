"""Gaia single spectra of HD 28495 B, fitted together with one free common spectrum, moved by one or two stars on the 491-day orbit of Gaia (period, shape, phase fixed)."""
import zipfile,io,numpy as np,pandas as pd,scipy.sparse as sp
from scipy.sparse.linalg import splu
C=299792.458; z=zipfile.ZipFile('gp/spA.bin'); R=pd.read_csv('gp/rvA.csv').set_index('transit_id'); D=[]
for n in z.namelist():
    d=pd.read_csv(io.BytesIO(z.read(n))); i=int(d.transit_id[0]); w=d.wavelength.values; k=np.isfinite(d.flux)&(d.flux_error>0)&(w>847)&(w<869)
    if k.sum()<500 or i not in R.index: continue
    y=d.flux.values; s=d.flux_error.values; c=np.polyfit(w[k]-858,y[k],1); q=np.polyval(c,w-858); y,s=y/q,s/q; m=np.isfinite(y)&k
    D.append((R.obs_time_rv[i]+2455197.5-2457000,np.log(w[m]/858.)*C,y[m],s[m],R.radial_velocity[i],R.radial_velocity_error[i],i))
D.sort(key=lambda a:a[0]); t=np.array([d[0] for d in D]); vg=np.array([d[4] for d in D]); eg=np.array([d[5] for d in D])
n=pd.read_csv('nss.csv'); n=n[(n.source_id==476247246758218112)].iloc[0]; P,e,w0,TP=n.period,n.eccentricity,np.radians(n.arg_periastron),2457936.875-2457000+n.t_periastron; INC=n.inclination
def shape(t,P=P,ph=0.):
    M=2*np.pi*((t-TP)/P-ph); E=M+0
    for _ in range(30): E=M+e*np.sin(E)
    f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(f+w0)+e*np.cos(w0)
S0=shape(t); ST=7.; G=np.arange(-4600,4600,ST); NG=len(G); H=sp.diags([1.,-2.,1.],[0,1,2],shape=(NG-2,NG)); PEN=(H.T@H)
def interp(x): a=(x-G[0])/ST; i=np.clip(a.astype(int),0,NG-2); b=a-i; m=len(x); return sp.csr_matrix((np.r_[1-b,b],(np.r_[np.arange(m),np.arange(m)],np.r_[i,i+1])),shape=(m,NG))
QS=[np.linalg.qr(np.vander(d[1]/4500,3))[0] for d in D]
# noise from the scatter around the common spectrum; continuum of each spectrum (3 numbers) refitted
def fit(vs,fs,Y=None,W=None,lam=200.,full=False,use=None):
    N=PEN*lam+sp.eye(NG)*1e-3; b=np.zeros(NG); yy=0
    for j,d in enumerate(D):
        if use is not None and not use[j]: continue
        A=sum(f*interp(d[1]-v[j]) for f,v in zip(fs,vs)).tocsr(); y=(d[2] if Y is None else Y[j])-1; w=1/SG[j]**2; Q=QS[j]; y1=y-Q@(Q.T@y); N=N+w*(A.T@A); b+=w*(A.T@y1); yy+=w*(y1@y1)
    T=splu(N.tocsc()).solve(b); c=yy-b@T; return (c,T) if full else c
SG=[np.median(d[3]) for d in D]
c,T=fit([0*t],[1.],full=True); SG=[1.4826*np.median(abs(d[2]-1-interp(d[1])@T)) for d in D]
if __name__=='__main__':
    print(len(D),'spectra; scatter per point middle %.3f'%np.median(SG),'orbit phase range of the shape term %.2f to %.2f'%(S0.min(),S0.max())); K=29.7847*(n.semi_major_axis/n.parallax)/(P/365.25)*np.sin(np.radians(INC))/np.sqrt(1-e*e); print('speed swing of the light point %.2f km/s'%K)
    c0=fit([0*t],[1.]); print('points',sum(len(d[1]) for d in D),'chi2 static %.0f'%c0); w=1/np.hypot(eg,.8)**2; A=np.c_[np.ones(len(t)),S0]; Ci=np.linalg.inv((A*w[:,None]).T@A); p=Ci@((A*w[:,None]).T@vg); print('Gaia speeds on this clock: swing %.2f +- %.2f'%(p[1],Ci[1,1]**.5))
    print('shift by Gaia speeds: gain %.1f'%(c0-fit([np.nan_to_num(vg,nan=-2.4)],[1.]))); print('one star, swing:',[(K,round(c0-fit([K*S0],[1.]),1)) for K in (-8,-4,-2,-1,0,1,2,4,8)])
    print('two equal stars, half split K:',[(K,round(c0-fit([K*S0,-K*S0],[.5,.5]),1)) for K in (2,4,6,7,8,9,10,12,15,20)])
