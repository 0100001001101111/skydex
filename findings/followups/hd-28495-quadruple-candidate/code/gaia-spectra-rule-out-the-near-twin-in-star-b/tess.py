"""TESS light round HD 28495 A and B: which rotation periods, and where in the image."""
import zipfile,io,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
A=(68.475242,64.633382); B=(68.449693,64.635552)
for s in sys.argv[1:]:
    z=zipfile.ZipFile('tc/s%s.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&(np.nanmedian(F,axis=(1,2))>1); t,F=t[k],F[k]; w=WCS(h[2].header); pa,pb=[w.all_world2pix([q],0)[0] for q in (A,B)]
    n=10; m=len(t)//n*n; t=t[:m].reshape(-1,n).mean(1); F=F[:m].reshape(-1,n,*F.shape[1:]).mean(1); med=np.median(F,0); bg=F[:,med<np.percentile(med,20)]; b=np.median(bg,1); F=F-b[:,None,None]
    yy,xx=np.mgrid[:F.shape[1],:F.shape[2]]
    print('S'+s,'A at',pa.round(1),'B at',pb.round(1),'cadences',len(t))
    ra=np.hypot(xx-pa[0],yy-pa[1])<3.5; rb=np.hypot(xx-pb[0],yy-pb[1])<1.1
    LA=F[:,ra].sum(1); LA/=np.median(LA); LB=F[:,rb].sum(1); LB/=np.median(LB); np.savetxt('lc_%s.csv'%s,np.c_[t,LA,LB],fmt='%.6f',delimiter=',',header='t,A,B',comments='')
    fr=np.arange(.05,12,.002)
    def hp(y): # sliding median of 1.5 d
        i=np.arange(len(t)); return y-np.array([np.median(y[abs(t-q)<.75]) for q in t])
    for nm,y in (('A',LA-1),('B pixels',LB-1),('B pixels, hp',hp(LB)),('A, hp',hp(LA)),('B pixels minus A, hp',hp(LB-LA))):
        g=abs(y-np.median(y))<6*1.4826*np.median(abs(y-np.median(y))); p=LombScargle(t[g],y[g]).power(fr,normalization='standard'); L=[]; q=p.copy()
        for _ in range(4): i=q.argmax(); L.append((round(1/fr[i],4),round(float(q[i]),3))); q[abs(fr-fr[i])<.12]=0
        print('  ',nm,'scatter %.5f'%np.std(y[g]),L)
