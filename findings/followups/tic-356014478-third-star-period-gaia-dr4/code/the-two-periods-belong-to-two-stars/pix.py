"""Where in the TESS pixels does the light go missing? Two model stars at the Gaia places; which of them dims?"""
import glob,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from who import P
O=np.genfromtxt('times_TARS.csv',delimiter=','); A=(254.306957,66.955449); B=(254.311266,66.955833); R=[]
for f in sorted(glob.glob('d/tc_*/*.fits')):
    s=int(f.split('tc_')[1][:2]); h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); ok=np.isfinite(t)&(np.array(d['QUALITY'])==0)&np.isfinite(F).all((1,2)); t,F=t[ok],F[ok]; w=WCS(h[2].header); a=np.array(w.all_world2pix([A],0)[0]); b=np.array(w.all_world2pix([B],0)[0]); yy,xx=np.mgrid[:F.shape[1],:F.shape[2]]
    D=[];V=[]
    for m in O[O[:,1]==s,2]:
        i=np.abs(t-m)*24<1.2; o=(np.abs(t-m)*24>2.6)&(np.abs(t-m)*24<6)
        if i.sum()<2 or (o&(t<m)).sum()<3 or (o&(t>m)).sum()<3: continue
        lo=F[o&(t<m)].mean(0);hi=F[o&(t>m)].mean(0); D.append((lo+hi)/2-F[i].mean(0))
    if len(D)<2: continue
    D=np.array(D); im=D.mean(0); M=np.median(F,0); M=M-np.percentile(M,15); c=(a+b)/2; q=(np.abs(xx-c[0])<2.3)&(np.abs(yy-c[1])<2.3)
    def cen(I): I=I-np.median(I[~q]); W=np.exp(-((xx-c[0])**2+(yy-c[1])**2)/2/1.2**2); x,y=c
        # gaussian-weighted centre
    def fitc(I):
        from scipy.optimize import least_squares
        g=lambda p:(p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[4]**2)+p[3]-I)[q]; r=least_squares(g,[max(I[q].max(),1e-3),c[0],c[1],0,.9],x_scale=[abs(I[q].max())+1e-3,.1,.1,1,.1],bounds=([0,c[0]-2,c[1]-2,-np.inf,.5],[np.inf,c[0]+2,c[1]+2,np.inf,1.6])); return r.x[1:3]
    u=(b-a)/np.hypot(*(b-a)); L=np.hypot(*(b-a)); z=(fitc(im)-fitc(M))@u*21; bs=[(fitc(D[np.random.default_rng(k).integers(0,len(D),len(D))].mean(0))-fitc(M))@u*21 for k in range(30)]; R.append((s,len(D),z,np.std(bs),L*21))
R=np.array(R); print('sector, dips, shift of the lost light from the blend towards the neighbour (arcsec), error, distance of the stars'); print(R.round(2)); w=1/(R[:,3]**2+.5**2); print('mean %.2f +- %.2f arcsec; spread/sqrt(n) %.2f. Expected about +3.1 if the neighbour dims, -3.1 if the TIC star dims'%((w*R[:,2]).sum()/w.sum(),w.sum()**-.5,R[:,2].std(ddof=1)/len(R)**.5))
