"""Does the star fall on the light-sensitive part of the TESS chip (columns 45-2092, rows 1-2048)? And do the pixels there record any sky?"""
import glob,warnings,numpy as np; warnings.filterwarnings('ignore'); from astropy.io import fits; from astropy.wcs import WCS; from base import POS
for f in sorted(glob.glob('good/*/*.fits')):
    k,s=f.split('/')[1].split('_'); h=fits.open(f); H=h[1].header; x,y=WCS(h[2].header).all_world2pix(*POS[k],0); c0,r0=H['1CRV5P'],H['2CRV5P']; F=h[1].data['FLUX']; ix,iy=int(round(float(x))),int(round(float(y))); m=np.nanmedian(F,0); e=np.array(h[1].data['FLUX_ERR'])
    print(k,'sector',s,'column %.1f row %.1f'%(c0+x,r0+y),'| median light at star %.1f, time spread %.2f, error column %.2f'%(m[iy,ix],np.nanstd(F[:,iy,ix]),np.nanmedian(e[:,iy,ix])),'| share of cutout pixels with an error above 0: %.2f'%(np.nanmedian(e,0)>0).mean(),'| light across the row:',np.round(m[iy,::3]).astype(int))
