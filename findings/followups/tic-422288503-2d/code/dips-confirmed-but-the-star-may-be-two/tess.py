"""TESS sector 91: is the dip there at the forecast time? Three-star image model, slow curve and background removed; planted dips show what could be seen."""
import zipfile,io,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.special import erf
P,T0=2.4276,3385.2055+2454833-2457000; eP=.0002
z=zipfile.ZipFile('tc/s91.zip'); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&(np.nanmedian(F,axis=(1,2))>1); t,F=t[k],F[k]; w=WCS(h[2].header)
import pandas as pd
n=pd.read_csv('kn.csv'); n=n[n.phot_g_mean_mag<18.6]; X,Y=w.all_world2pix(n.ra,n.dec,0); fl=10**(-.4*(n.phot_rp_mean_mag.fillna(n.phot_g_mean_mag-.7).values-10))*15000; tg=(n.source_id==3610124216509094528).values
yy,xx=np.mgrid[:13,:13]
def psf(x,y,s): g=lambda c,x0:.5*(erf((c+.5-x0)/s/2**.5)-erf((c-.5-x0)/s/2**.5)); return g(xx,x)*g(yy,y)
from scipy.optimize import minimize
m=np.median(F,0); box=(abs(xx-6.3)<4.6)&(abs(yy-6.5)<4.6)
def des(q): dx,dy,s=q; M=[psf(a+dx,b+dy,s) for a,b in zip(X,Y)]; o=~tg; return np.array([M[i] for i in np.where(tg)[0]]+[sum(M[i]*fl[i] for i in np.where(o)[0])/1e3,np.ones_like(m),xx-6.,yy-6.]).reshape(5,-1).T[box.ravel()]
c=lambda q:np.linalg.lstsq(des(q),m[box],rcond=None)[1][0]; q=minimize(c,[0,0,.7],method='Nelder-Mead').x; A=des(q); b=np.linalg.lstsq(A,m[box],rcond=None)[0]; print('image model shift %.2f %.2f width %.2f; light of the red dwarf %.0f e/s (from its magnitude %.0f)'%(*q,b[0],fl[tg][0]))
L=np.linalg.lstsq(A,F[:,box].T,rcond=None)[0]; f=L[0]; f0=fl[tg][0]
def flat(f):
    x=t-t[0]; dt=.8; kn=np.arange(0,x[-1]+dt,dt); a=np.clip(1-abs(x[:,None]-kn[None])/dt,0,None); a=a[:,a.sum(0)>5]; bg=(L[2]-np.median(L[2]))/np.std(L[2]); A_=np.c_[a,bg,bg**2]; g=np.isfinite(f)
    for _ in range(8): b_=np.linalg.lstsq(A_[g],f[g],rcond=None)[0]; r=f-A_@b_; sd=1.4826*np.median(abs(r[g])); g=abs(r)<4*sd
    return r,g,np.std(r[g])
def sig(f,off):
    r,g,sd=flat(f); o=[]
    N=round((t.mean()-T0)/P)
    for s in off: ph=((t-T0-s+P/2)%P)-P/2; i=g&(abs(ph)<.026); o.append((-r[i].mean(),sd/np.sqrt(i.sum())))
    return np.array(o)
if __name__=='__main__':
    N=round((t.mean()-T0)/P); e=N*eP; print('sector 91:',len(t),'images, orbit number',N,'forecast error %.2f d'%e); off=np.arange(-P/2,P/2,.01); o=sig(f,off); z_=o[:,0]/o[:,1]; print('red noise factor %.2f'%z_.std()); near=abs(off)<2*e
    print('forecast window +-%.2f d: best %.2f +- %.2f e/s (%.1f sigma) at %.2f d; whole orbit best %.1f sigma at %.2f d'%(2*e,*o[near][z_[near].argmax()],z_[near].max(),off[near][z_[near].argmax()],z_.max(),off[z_.argmax()]))
    a=[]
    for s in np.arange(-1.1,1.1,.1): r_=f-.0064*f0*(abs(((t-T0-s+P/2)%P)-P/2)<.0273); q_=sig(r_,[s])[0]-sig(f,[s])[0]*np.array([1,0]); a.append(q_[0]/q_[1])
    print('a planted dip of 0.64%% adds %.1f sigma (formal), %.1f with red noise'%(np.mean(a),np.mean(a)/z_.std()))
