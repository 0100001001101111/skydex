"""Own TESS light around each eclipse of TIC 463343422: sum of pixels within 1.6 px minus the median of dark pixels; 10-minute medians -> win.csv"""
import zipfile,io,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
T1,P,S=2460053.94381-2457000,21.199533,.26417; o=[]
for s in(10,37,63,64,90,111):
    z=zipfile.ZipFile('tc/s%d.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2)); t,F=t[k],F[k]; px=WCS(h[2].header).all_world2pix([(153.633153,-55.402237)],0)[0]; yy,xx=np.mgrid[:11,:11]; r=np.hypot(xx-px[0],yy-px[1]); med=np.median(F,0); sky=(r>3)&(med<np.percentile(med,25)); L=F[:,r<1.6].sum(1)-np.median(F[:,sky],1)*(r<1.6).sum(); dt=np.median(np.diff(t))
    for n in range(-80,70):
        for typ in(0,1):
            c=T1+P*(n+S*typ); g=abs(t-c)<.8; x=(t[g]-c)*24
            if g.sum()<30 or (abs(x)<3).sum()<8 or (x<-9).sum()<4 or (x>9).sum()<4: continue
            y=L[g]; b=abs(x)>8.5; A=np.vander(x,2); q=np.linalg.lstsq(A[b],y[b],rcond=None)[0]; e=y-A@q; sd=1.4826*np.median(abs(e[b]-np.median(e[b]))); b&=abs(e)<4*sd; q=np.linalg.lstsq(A[b],y[b],rcond=None)[0]; e=y-A@q; m=max(1,int(round(1/6/24/dt))); 
            for i in range(0,len(x)-m+1,m): o.append((s,n,typ,t[g][i:i+m].mean(),np.median(e[i:i+m]),sd/m**.5*1.2,max(dt*m,dt)))
            print('S%d cycle %d %s depth %.1f e/s, noise %.1f, light in circle %.0f'%(s,n,('primary','secondary')[typ],-np.median(e[abs(x)<1.5]),sd,np.median(L)))
np.savetxt('win.csv',o,delimiter=',',header='sector,cycle,type,t,y,e,exp',comments='',fmt='%.6f')
