"""Own TESS light curve from the image cutouts: python lc.py <star> <sector> -> own_<star>_s<sector>.npz (star and a grid of other places, e/s)
median image out; per image a curved sky and image shifts fitted and removed; then a running 0.8-day median; then a spot (sigma 0.75 px) fitted at each place"""
import sys,glob,warnings,numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import median_filter,correlate
from base import POS
warnings.filterwarnings('ignore'); k,s=sys.argv[1],int(sys.argv[2]); h=fits.open(glob.glob(f'tc/{k}_{s}/*.fits')[0]); d=h[1].data
t=np.array(d['TIME'],float); q=np.array(d['QUALITY'],int); ok=np.isfinite(t)&((q&~(1024|4096))==0); F=np.array(d['FLUX'],np.float32)[ok]; t=t[ok]; g=np.isfinite(F).all((1,2)); F=F[g]; t=t[g]; cad=np.median(np.diff(t))*24
M=np.median(F,0); w=WCS(h[2].header); x0,y0=w.all_world2pix(*POS[k],0); ix,iy=int(round(float(x0))),int(round(float(y0)))
Y,X=np.mgrid[:F.shape[1],:F.shape[2]]; gy,gx=np.gradient(M); x_,y_=(X.ravel()-12)/12,(Y.ravel()-12)/12; A=np.stack([np.ones(M.size),x_,y_,x_*y_,x_**2,y_**2,gx.ravel(),gy.ravel()],1)
def clean(D):
    D2=D.reshape(len(t),-1); wt=1/np.maximum(np.median(np.abs(np.diff(D2,axis=0)),0),1e-2); C=np.linalg.lstsq(A*wt[:,None],(D2*wt).T,rcond=None)[0]; return (D2-(A@C).T).reshape(D.shape).astype(np.float32)
F=clean(F-M); yy,xx=np.mgrid[-2:3,-2:3]; p=np.exp(-((xx-x0+ix)**2+(yy-y0+iy)**2)/2/.75**2)/(2*np.pi*.75**2); K=np.linalg.pinv(np.stack([p.ravel(),np.ones(25)],1))[0].reshape(5,5)
pos=[(0,0)]+[(a,b) for a in range(-9,10,2) for b in range(-9,10,2) if a*a+b*b>=9]
S=np.stack([(F[:,iy+a-2:iy+a+3,ix+b-2:ix+b+3]*K).sum((1,2)) for a,b in pos],1); W=int(round(19.2/cad))|1; cut=np.where(np.diff(t)>.4)[0]+1
for a,b in zip(np.r_[0,cut],np.r_[cut,len(t)]): S[a:b]-=median_filter(S[a:b],size=(min(W,2*((b-a)//2)+1),1),mode='nearest')
np.savez(f'own_{k}_s{s}.npz',t=t,S=S,cad=cad,pos=pos); print(k,s,len(t),'cadence min %.1f'%(cad*60),'scatter %.2f e/s'%(1.4826*np.median(np.abs(S[:,0]))),'days %.1f-%.1f'%(t[0],t[-1]))
