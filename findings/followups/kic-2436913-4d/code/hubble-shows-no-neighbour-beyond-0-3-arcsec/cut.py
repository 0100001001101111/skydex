"""Cut a piece of 50 x 50 arcsec around the star out of the big Hubble images without fetching them whole. python3 cut.py ra dec tag file ..."""
import sys,requests,numpy as np,time
from astropy.io import fits
from astropy.wcs import WCS
ra,de,tag=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
def get(u,a,b):
    for _ in range(4):
        try:
            r=requests.get(u,headers={'Range':'bytes=%d-%d'%(a,b-1)},timeout=80)
            if r.status_code==206: return r.content
        except Exception: pass
        time.sleep(2)
    raise SystemExit('no answer '+u)
def header(u,off):
    b=b''
    while True:
        b+=get(u,off+len(b),off+len(b)+2880*12); 
        for k in range(2880,len(b)+1,2880):
            if any(b[k-2880+i:k-2880+i+80].rstrip()==b'END' for i in range(0,2880,80)): return fits.Header.fromstring(b[:k].decode('latin1')),off+k
for f in sys.argv[4:]:
    root=f.split('_')[0]; u='https://stpubdata.s3.amazonaws.com/hst/public/%s/%s/%s'%(root[:4],root,f)
    h0,o=header(u,0); h,o=header(u,o); w=WCS(h); x,y=w.all_world2pix(ra,de,0); sc=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; n=int(25/sc); nx,ny=h['NAXIS1'],h['NAXIS2']
    y0,y1=max(0,int(y)-n),min(ny,int(y)+n); x0,x1=max(0,int(x)-n),min(nx,int(x)+n); b=get(u,o+y0*nx*4,o+y1*nx*4); d=np.frombuffer(b,'>f4').reshape(y1-y0,nx)[:,x0:x1].astype('f4')
    c=h.copy(); c['CRPIX1']-=x0; c['CRPIX2']-=y0; c['FILT']=str(h0.get('FILTER') or h0.get('FILTER1')+'/'+h0.get('FILTER2')); c['EXPT']=h0['EXPTIME']; c['DATEO']=h0['DATE-OBS']; c['INS']=h0['INSTRUME']+' '+str(h0.get('DETECTOR'))
    for k in('CHECKSUM','DATASUM'): c.pop(k,None)
    fits.HDUList([fits.PrimaryHDU(),fits.ImageHDU(d,c)]).writeto('d/%s_%s'%(tag,f),overwrite=True); i,j=int(y)-y0,int(x)-x0
    print(f,c['INS'],c['FILT'],c['DATEO'],c['EXPT'],'s scale %.4f shape %s near the star max %.1f'%(sc,d.shape,np.nanmax(d[i-5:i+6,j-5:j+6])),flush=True)
