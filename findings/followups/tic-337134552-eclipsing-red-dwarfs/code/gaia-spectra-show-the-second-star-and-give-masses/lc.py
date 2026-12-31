"""Eclipses in the TESS light: 2-minute SPOC data (S42) and own apertures from the full images."""
import zipfile,io,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
P,T0=.983124,.9519
def flat(t,f,w=.12):
    ph=((t-T0)/P+.25)%.5-.25; o=abs(ph)>.035; y=f.copy(); 
    for i in range(len(t)):
        k=o&(abs(t-t[i])<w*1.6)
        if k.sum()<8 or not (t[k].min()<t[i]<t[k].max()): y[i]=np.nan; continue
        b=np.polyfit(t[k]-t[i],f[k],2); y[i]=f[i]/b[-1]
    return y
h=fits.open('tc/s42.fits'); d=h[1].data; print('S42 crowding share of target light',h[1].header['CROWDSAP'],'flux share',h[1].header['FLFRCSAP'],'Tmag',h[0].header['TESSMAG'])
k=(d['QUALITY']==0)&np.isfinite(d['PDCSAP_FLUX']); t=d['TIME'][k].astype(float); f=d['PDCSAP_FLUX'][k].astype(float); f/=np.median(f); y=flat(t,f); g=np.isfinite(y); np.savetxt('lc42.csv',np.c_[t[g],y[g]],fmt='%.6f',delimiter=',',header='t,f',comments='')
print('S42 points',g.sum(),'scatter',np.std(y[g][abs(((t[g]-T0)/P+.25)%.5-.25)>.04]).round(4))
for s in (43,70,71):
    z=zipfile.ZipFile('tc/c%d.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&(np.nanmedian(F,axis=(1,2))>1); t,F=t[k],F[k]; px=WCS(h[2].header).all_world2pix([(34.0669,10.2179)],0)[0]; yy,xx=np.mgrid[:11,:11]; r=np.hypot(xx-px[0],yy-px[1]); med=np.median(F,0); b=np.median(F[:,(r>3.5)&(med<np.percentile(med,40))],1); L=(F-b[:,None,None])[:,r<1.6].sum(1); L/=np.median(L); y=flat(t,L); g=np.isfinite(y)&(abs(y-1)<.3); np.savetxt('lc%d.csv'%s,np.c_[t[g],y[g]],fmt='%.6f',delimiter=',',header='t,f',comments=''); q=((t[g]-T0)/P+.25)%1-.25; print('S%d'%s,'pixel',px.round(1),g.sum(),'cadence %.0f s'%(86400*np.median(np.diff(t))),'depths',(1-np.median(y[g][abs(q)<.006])).round(4),(1-np.median(y[g][abs(q-.5)<.006])).round(4),'scatter',np.std(y[g][(abs(q)>.04)&(abs(q-.5)>.04)]).round(4))
