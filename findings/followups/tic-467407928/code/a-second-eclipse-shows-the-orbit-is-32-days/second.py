"""The shallow dip 15.8 days after the eclipse of TIC 467407928: seen each time? where in the pixels?"""
import glob,numpy as np
from tess import cut,light,P,T0
from astropy.wcs import WCS
from astropy.io import fits
for f in sorted(glob.glob('d/tc_467_*/*.fits')):
    s=int(f.split('_')[2].split('/')[0]); T,L,bg=light(f)
    if np.median(L)<1000: continue
    for off,nm in ((0,'main'),(15.8,'second')):
        e=np.round((T.mean()-T0-off)/P)
        for n in (e-1,e,e+1):
            c=T0+off+n*P; q=(T-c)*24; o=(np.abs(q)>7)&(np.abs(q)<20)
            if (o&(q<0)).sum()<12 or (o&(q>0)).sum()<12 or (np.abs(q)<7).sum()<20: continue
            p=np.polyfit(q[o],L[o],1); z=1-L/np.polyval(p,q); g=np.arange(-9,9.1,.5); prof=np.array([z[np.abs(q-x)<.51].mean() for x in g]); j=prof.argmax(); print('S%d %s cycle %d BTJD %.2f depth(3h) %.2f%% scatter %.2f%% deepest %.2f%% at %+.1f h | '%(s,nm,n,c,100*z[np.abs(q)<1.5].mean(),100*z[o].std(),100*prof.max(),g[j]),' '.join('%.1f'%(100*x) for x in prof[::2]))
            t,F=cut(f); h=(t-c)*24; k0=h<20; a=F[(h>-14)&(h<-7)].mean(0); b=F[(h>7)&(h<14)].mean(0); D=(a+b)/2-F[np.abs(h-(g[j] if nm=='second' else 0))<2].mean(0); D=D-np.median(D); m=np.unravel_index(D.argmax(),D.shape); yy,xx=np.mgrid[:11,:11]; W=np.clip(D,0,None)*(((xx-m[1])**2+(yy-m[0])**2)<6); print('      peak pixel x %d y %d, centre %.2f %.2f, value %.0f e/s'%(m[1],m[0],(W*xx).sum()/W.sum(),(W*yy).sum()/W.sum(),D.max()))
w=WCS(fits.open(f)[2].header); print('star at',w.all_world2pix([[168.350674,-61.403624]],0))
