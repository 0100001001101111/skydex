"""Star-shaped light changes at EVERY pixel of 31x31 TESS cutouts, sector by sector.
usage: python maps.py <sector>  -> cube_s<sector>.npz (time, change of light in e/s for each position, exposure in hours)
Steps: 10-minute bins; median image of the sector subtracted; in every image a curved sky and two image-shift patterns are fitted and removed;
then each pixel minus its own running 0.8-day median (NOT before the sky: on a steady ramp a running median copies the ramp and eats the signal);
then a Gaussian spot (sigma 0.75 px) plus a constant is fitted at every pixel position (5x5 pixels)."""
import sys,glob,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter,correlate
warnings.filterwarnings('ignore')
s=int(sys.argv[1]); h=fits.open(glob.glob(f'tc/s{s}/*.fits')[0]); d=h[1].data
t=np.array(d['TIME'],float); q=np.array(d['QUALITY'],int); ok=np.isfinite(t)&((q&~(1024|4096))==0)
F=np.array(d['FLUX'],dtype=np.float32)[ok]; t=t[ok]; g=np.isfinite(F).all((1,2)); F=F[g]; t=t[g]
raw=np.median(np.diff(t))*24
if raw<.1:                                   # 200 s -> 10 min
    k=np.round((t-t[0])*24*6).astype(int); u,i=np.unique(k,return_inverse=True); n=np.bincount(i)
    B=np.zeros((len(u),)+F.shape[1:],np.float32); np.add.at(B,i,F); F=B/n[:,None,None]; t=np.bincount(i,t)/n; m=n==3; F=F[m]; t=t[m]
cad=max(raw,1/6)
w=WCS(h[2].header); y=2018.65+(np.median(t)-1354)/365.25-2016
x0,y0=w.all_world2pix(7.542034504-105.743/3.6e6*y/np.cos(np.radians(34.45)),-34.450059259-281.914/3.6e6*y,0)
ix,iy=int(round(float(x0))),int(round(float(y0))); PL=len(sys.argv)>2
if PL:                                       # python maps.py <sector> plant : 4% dips of a 16.2-mag star put into the raw images at quiet places, one random phase each (plant.py reads them back)
    from plant import places,FL,P,T0
    yy,xx=np.mgrid[:F.shape[1],:F.shape[2]]
    for a,b,ph in places():
        h=np.abs((t-(T0+ph)+P/2)%P-P/2)*24; g=np.clip(np.minimum(h+cad/2,.2)-np.maximum(h-cad/2,-.2),0,None)/cad
        F=F-(.04*FL*g)[:,None,None]*(np.exp(-((xx-ix-b-(x0-ix))**2+(yy-iy-a-(y0-iy))**2)/2/.75**2)/(2*np.pi*.75**2))
    F=F.astype(np.float32)
bg=np.median(F,(1,2)); M=np.median(F,0)
Y,X=np.mgrid[:F.shape[1],:F.shape[2]]; gy,gx=np.gradient(M); x_,y_=(X.ravel()-15)/15,(Y.ravel()-15)/15
A=np.stack([np.ones(M.size),x_,y_,x_*y_,x_**2,y_**2,gx.ravel(),gy.ravel()],1)
def clean(D):                                # per image: curved sky and image shifts out; weights favour quiet pixels, one linear fit
    D2=D.reshape(len(t),-1); d=np.abs(np.diff(D2,axis=0)); wt=1/np.maximum(np.median(d,0),1e-2)
    C=np.linalg.lstsq(A*wt[:,None],(D2*wt).T,rcond=None)[0]; return (D2-(A@C).T).reshape(D.shape).astype(np.float32)
F=clean(F-M)
D=np.empty_like(F); W=int(round(19.2/cad))|1  # 0.8 day window, separately in each stretch without gaps
cut=np.where(np.diff(t)>.4)[0]+1
for a,b in zip(np.r_[0,cut],np.r_[cut,len(t)]):
    D[a:b]=F[a:b]-median_filter(F[a:b],size=(min(W,2*((b-a)//2)+1),1,1),mode='nearest')
D=clean(D)
def kern(fx,fy):
    yy,xx=np.mgrid[-2:3,-2:3]; p=np.exp(-((xx-fx)**2+(yy-fy)**2)/2/.75**2)/(2*np.pi*.75**2)
    G=np.stack([p.ravel(),np.ones(25)],1); return np.linalg.pinv(G)[0].reshape(5,5)
ix,iy=int(round(float(x0))),int(round(float(y0))); K=kern(x0-ix,y0-iy)   # same sub-pixel phase as the dwarf everywhere
S=np.stack([correlate(im,K,mode='nearest') for im in D]).astype(np.float32)
np.savez(f"{'plant' if PL else 'cube'}_s{s}.npz",t=t,S=S,cad=cad,bg=bg,x0=float(x0),y0=float(y0),ix=ix,iy=iy,M=M)
print(s,len(t),'cadence h %.3f'%cad,'dwarf at %.2f %.2f'%(x0,y0),'scatter e/s %.2f'%(1.4826*np.median(np.abs(S[:,iy,ix]))),'cube median scatter %.2f'%np.median(1.4826*np.median(np.abs(S),0)))
