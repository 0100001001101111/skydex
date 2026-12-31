"""Three stars in the Gaia single spectra of HD 215532: joint fit of both orbits with free line patterns.
python joint.py [1|3] [harps]: one common pattern with three strengths, or three free patterns; optionally with the HARPS iron peaks of the entry."""
import zipfile,io,sys,numpy as np,pandas as pd,scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.optimize import least_squares
C=299792.458; T0=2457936.875
z=zipfile.ZipFile('gp/sp.bin'); R=pd.read_csv('gp/rv2.csv').set_index('transit_id'); D=[]
for nm in z.namelist():
    d=pd.read_csv(io.BytesIO(z.read(nm))); i=int(d.transit_id[0]); w=d.wavelength.values; k=np.isfinite(d.flux)&(d.flux_error>0)&(w>847)&(w<869)
    if k.sum()<500: print('skipped',nm,k.sum()); continue
    if i not in R.index: print('no time',i); continue
    y=d.flux.values; s=d.flux_error.values; c=np.polyfit(w[k]-858,y[k],1); q=np.polyval(c,w-858); y,s=y/q,s/q; m=np.isfinite(y)&k
    D.append((R.obs_time_rv[i]+2455197.5-T0,np.log(w[m]/858.)*C,y[m],s[m],i))
D.sort(key=lambda a:a[0]); t=np.array([d[0] for d in D])
ST=6.; G=np.arange(-4200,4200,ST); NG=len(G); H=sp.diags([1.,-2.,1.],[0,1,2],shape=(NG-2,NG)).tocsr()
def interp(x): a=(x-G[0])/ST; i=np.clip(a.astype(int),0,NG-2); b=a-i; m=len(x); return sp.csr_matrix((np.r_[1-b,b],(np.r_[np.arange(m),np.arange(m)],np.r_[i,i+1])),shape=(m,NG))
QS=[np.linalg.qr(np.vander(d[1]/4500,3))[0] for d in D]; SG=np.array([max(np.median(d[3]),.004) for d in D])
def kep(t,P,tp,ec,om):
    ec=min(ec,.9)
    M=2*np.pi*(t-tp)/P; E=M+ec*np.sin(M)
    for _ in range(12): E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2)); return np.cos(f+om)+ec*np.cos(om)
# p: KA, KBC, Pout, Tp, ecosw, esinw, KB, KC, Pin, T(max speed of B), h, k, strength B, strength C
def vel(p,t):
    KA,KG,PO,TP,ec,es,KB,KC,PI,TI,h,k=p[:12]; o=kep(t,PO,TP,np.hypot(ec,es),np.arctan2(es,ec)); u=2*np.pi*(t-TI)/PI; i=np.cos(u)+h*np.cos(2*u)+k*np.sin(2*u)  # small-e expansion
    return np.array([KA*o,-KG*o+KB*i,-KG*o-KC*i])
def solve(p,mode,use=None,lam=30.,full=False,YY=None,tt=None):
    v=vel(p,t); nb=1 if mode==1 else 3; N=sp.block_diag([(H.T@H)*lam+sp.eye(NG)*(1e-3 if mode==1 else .05)]*nb).tocsc(); b=np.zeros(NG*nb); AA=[]
    for j,d in enumerate(D):
        if use is not None and not use[j]: AA.append(None); continue
        L=[interp(d[1]-v[q,j]) for q in range(3)]; A=(L[0]+p[12]*L[1]+p[13]*L[2]).tocsr() if mode==1 else sp.hstack(L).tocsr(); y=(d[2] if YY is None else YY[j])-1; Q=QS[j]; w=1/SG[j]**2; N=N+w*(A.T@A); b+=w*(A.T@(y-Q@(Q.T@y))); AA.append((A,y))
    T=splu(N.tocsc()).solve(b); r=[]
    for j,a in enumerate(AA):
        if a is None: continue
        x=a[1]-a[0]@T; x=x-QS[j]@(QS[j].T@x); r.append(x/SG[j])
    if full: return r,T
    return np.concatenate(r+[np.sqrt(lam)*(H@T[q*NG:(q+1)*NG]) for q in range(nb)])
X0=np.array([21.75,11.9,922.,-356.3,.288*np.cos(2.85),.288*np.sin(2.85),64.,62.,9.8556,0.,0.,0.,.8,.8]); SC=np.array([1,1,10,10,.05,.05,1,1,.001,.02,.02,.02,.05,.05])
from astropy.time import Time
import astropy.units as u
from astropy.coordinates import SkyCoord,EarthLocation
def harps():
    h=pd.read_csv('ent/iron-peaks.csv'); h=h[(h['mask']=='all')&(h.n_peaks_up_to_3==3)]; h=h[h.exposure<8]; tm=Time(h.mjd_utc_mid.values,format='mjd',scale='utc',location=EarthLocation.from_geodetic(-70.7345,-29.2584,2400)); l=tm.light_travel_time(SkyCoord(341.778773,-60.07605,unit='deg'),'barycentric',ephemeris='builtin'); return (tm.tdb+l).jd-T0,h[['middle_or_second','left','right']].values.T
if __name__=='__main__':
    print(len(D),'spectra, days %.0f to %.0f'%(t[0],t[-1]),'noise per point',np.percentile(SG,[10,50,90]).round(4),'points',sum(len(d[1]) for d in D))
