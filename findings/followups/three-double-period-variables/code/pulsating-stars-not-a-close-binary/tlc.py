"""TESS image cutouts to light curves: 3x3 pixels at the star, local sky, slow changes removed"""
import zipfile,io,glob,re,numpy as np,warnings
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore'); S={'4607':(267.076812,34.326106),'8588':(176.040792,60.508611),'4567':(258.40691817,21.93654692)}
def cube(f):
    k,s=re.match(r'tc/(\w+)_(\d+)',f).groups(); z=zipfile.ZipFile(f); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; F=d['FLUX'].astype(float); t=d['TIME']+0.; ok=(d['QUALITY']==0)&np.isfinite(t)&(np.nansum(F,(1,2))>0); x,y=WCS(h[2].header).all_world2pix(*S[k],0); return k,int(s),t[ok],F[ok],float(x),float(y)
def flat(t,y,w=.35):
    e=np.diff(t).min()*0+np.median(np.diff(t)); o=np.empty_like(y)
    for i in range(len(t)):
        m=abs(t-t[i])<w/2; o[i]=np.median(y[m])
    r=y-o; g=1.4826*np.median(abs(r-np.median(r))); k=abs(r)<5*g; e=np.array([np.count_nonzero(abs(t-a)<w/2)*e/w for a in t]); return r,k&(e>.6)
if __name__=='__main__':
    D={}
    for f in sorted(glob.glob('tc/*.zip')):
        k,s,t,F,x,y=cube(f); Y,X=np.mgrid[:F.shape[1],:F.shape[2]]; ap=(abs(X-round(x))<=1)&(abs(Y-round(y))<=1); r=np.hypot(X-x,Y-y); med=np.nanmedian(F,0); sky=(r>3)&(med<=np.nanpercentile(med[r>3],35)); b=np.nanmedian(F[:,sky],1); a=F[:,ap].sum(1)-9*b; q,m=flat(t,a); D[f'{k}_{s}_t']=t[m]; D[f'{k}_{s}_f']=q[m]; D[f'{k}_{s}_x']=np.array([np.median(np.diff(t))*1440,np.median(a)])
        print(k,s,len(t),m.sum(),'cadence %.1f min'%(np.median(np.diff(t))*1440),'light %.0f e/s scatter %.1f'%(np.median(a),q[m].std()))
    np.savez('tess.npz',**D)
