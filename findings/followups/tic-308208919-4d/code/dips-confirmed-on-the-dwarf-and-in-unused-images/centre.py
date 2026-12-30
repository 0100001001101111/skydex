"""Where on the sky is the lost light? Fits dips at trial places (0.1 pixel steps) directly to the summed difference image, errors from the same fit with the noise of 300 other phases added to a perfect 4% dip at the dwarf."""
import numpy as np
from dip import *
from maps_kern import kern
# the map z is (star shape * spot fit)/noise: its model is a spot of width sqrt(2)*0.75 px
yy,xx=np.mgrid[-3:4,-3:4]; G=[(a,b,np.exp(-((xx-a)**2+(yy-b)**2)/4/.75**2)) for a in np.arange(-1.6,1.61,.1) for b in np.arange(-1.6,1.61,.1)]
K=np.stack([g[2].ravel()/np.sqrt((g[2]**2).sum()) for g in G])
def cen(m): c=K@m.ravel(); return G[int(c.argmax())][:2]
def cut(shift,secs=SEC): return fit(shift,secs=secs,full=True)[0][8:15,8:15]
if __name__=='__main__':
    D=cut(0); print('centre of lost light x %.1f y %.1f px'%cen(D)); rng=np.random.default_rng(3); spot=np.exp(-(xx**2+yy**2)/4/.75**2)*D[3,3]
    R=np.array([cen(spot+cut(s)) for s in rng.uniform(.06,P-.06,300)]); print('error x %.2f y %.2f px, 90%% within %.2f px'%(R[:,0].std(),R[:,1].std(),np.percentile(np.hypot(*R.T),90)))
    import glob,warnings; warnings.filterwarnings('ignore')
    from astropy.io import fits; from astropy.wcs import WCS
    for s in SEC:
        w=WCS(fits.open(glob.glob(f'tc/s{s}/*.fits')[0])[2].header); a=w.all_world2pix([[7.5420,-34.4501],[7.5400,-34.4496],[7.54886,-34.44239]],0); print(s,'quasar offset px',np.round(a[1]-a[0],2),'33-arcsec star',np.round(a[2]-a[0],2))
