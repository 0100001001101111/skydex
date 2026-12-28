"""Light curves from TESScut pixels: aperture 1.6-2.6 pixels, local sky, clock corrected for the star itself."""
import glob,numpy as np,bary,warnings
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter
warnings.filterwarnings('ignore')
XY={'a':(309.92656,35.41563),'b':(171.76214,-69.23454)}
def cut(k,s,rad=2.3):
    p=glob.glob(f'tc/{k}_{s}/*.fits')
    if not p:return None
    h=fits.open(p[0]);d=h[1].data;ra,de=XY[k];sh,ok=bary.shift(h,ra,de);t=np.array(d['TIME'],float)+sh;c=np.array(d['FLUX'],float);x0,y0=[float(v) for v in WCS(h[2].header).all_world2pix(ra,de,0)]
    yy,xx=np.mgrid[:c.shape[1],:c.shape[2]];r=np.hypot(yy-y0,xx-x0);A=r<rad;m=np.nanmedian(c,0);B=(r>rad+1)&(m<np.nanpercentile(m[r>rad+1],35))
    bg=np.nanmedian(c[:,B],1);f=np.nansum(c[:,A],1)-bg*A.sum();q=ok&(np.array(d['QUALITY'])==0)&np.isfinite(t)&np.isfinite(f)&(f!=0)&(np.nanmedian(c[:,A],1)!=0);return t[q],f[q],bg[q],c[q],(x0,y0),np.median(sh[ok])*86400
def lcs(k,S,rad=2.3,w0=1.0):
    O=[]
    for s in S:
        z=cut(k,s,rad)
        if z is None or len(z[0])<200:print('no data',k,s);continue
        t,f,bg,c,xy,sh=z;y=f/np.median(f);g=bg<np.percentile(bg,30)+4*1.48*np.median(abs(bg-np.percentile(bg,30)))+.02*np.median(f)/16;t,y=t[g],y[g]
        n=max(1,int(round((10/1440)/np.median(np.diff(t)))))      # 10-minute bins
        if n>1:
            i=np.floor(t/(10/1440));u,j=np.unique(i,return_inverse=True);m=np.bincount(j);t,y=np.bincount(j,t)/m,np.bincount(j,y)/m
        dt=np.median(np.diff(t));v=np.zeros(len(t));ok=np.ones(len(t),bool);br=np.r_[0,np.where(np.diff(t)>.4)[0]+1,len(t)];w=int(w0/dt)|1
        for a,b in zip(br[:-1],br[1:]):
            if b-a<w*1.5:ok[a:b]=False;continue
            v[a:b]=y[a:b]/median_filter(y[a:b],w,mode='nearest')-1;e=int(.3/dt);ok[a:a+e]=False;ok[b-e:b]=False
        ok&=abs(v)<5*1.48*np.median(abs(v))+.02;O.append((s,t[ok],v[ok]*1e6));O[-1]+=()
    return O
if __name__=='__main__':
    for k,S in(('a',(14,15,41,55,75,82)),('b',(10,11,37,38,64,65,100))):
        for s in S:
            z=cut(k,s)
            if z is None:print(k,s,'none');continue
            print(k,s,'frames',len(z[0]),'flux %.0f'%(np.median(z[1]) if len(z[1]) else 0),'star at pixel',np.round(z[4],2),'clock shift for the star %.1f s'%z[5])
        for a in lcs(k,S):print('  S%d points %d noise %.0f ppm'%(a[0],len(a[1]),1.48*np.median(abs(a[2]))))
