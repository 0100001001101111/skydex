"""Forced fluxes (peak at the FIRST position, beam-shaped source) in every VLASS image; error = scatter of the same measurement at 4,000 empty places nearby"""
import numpy as np,glob,csv
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates as mc
P=(132.4602208,47.9311500); SN=(132.459524,47.930202)
F=[l.split('\t') for l in open('first.tsv') if l[:1].isdigit()]; F=np.array([[float(x) if x.strip() else np.nan for x in l] for l in F])
rng=np.random.default_rng(1); out=[]
def beam(h,s): 
    b=[h['BMAJ'],h['BMIN']]; return np.pi*b[0]*b[1]/4/np.log(2)/s**2
for f in ['im/ql1.fits','im/ql2.fits','im/ql3.fits','im/se2.image.pbcor.tt0.fits','im/se3.image.pbcor.tt0.fits']:
    H=fits.open(f)[0]; d=np.squeeze(H.data).astype(float)*1e3; w=WCS(H.header).celestial; s=abs(H.header['CDELT2']); B=beam(H.header,s)
    g=lambda p:mc(d,[[w.wcs_world2pix([p],0)[0][1]],[w.wcs_world2pix([p],0)[0][0]]],order=3)[0] if np.isfinite(d).all() else mc(np.nan_to_num(d),[[w.wcs_world2pix([p],0)[0][1]],[w.wcs_world2pix([p],0)[0][0]]],order=3)[0]
    x0,y0=w.wcs_world2pix([P],0)[0]; R=240/3600/s; Y,X=np.indices(d.shape); 
    a=rng.uniform(0,6.283,4000); r=np.sqrt(rng.uniform((15/3600/s)**2,R**2,4000)); v=mc(np.nan_to_num(d),[y0+r*np.sin(a),x0+r*np.cos(a)],order=3); e=1.4826*np.median(abs(v-np.median(v)))
    def ap(cx,cy,q): return d[int(cy)-60:int(cy)+61,int(cx)-60:int(cx)+61][np.hypot(X[int(cy)-60:int(cy)+61,int(cx)-60:int(cx)+61]-cx,Y[int(cy)-60:int(cy)+61,int(cx)-60:int(cx)+61]-cy)<q].sum()/B
    q=5/3600/s; A=ap(x0,y0,q); va=[ap(x0+rr*np.cos(aa),y0+rr*np.sin(aa),q) for rr,aa in zip(r[:600],a[:600])]; ea=1.4826*np.median(abs(np.array(va)-np.median(va)))
    k=d[int(y0)-12:int(y0)+13,int(x0)-12:int(x0)+13]; j=np.unravel_index(np.argmax(k),k.shape)
    # flux scale from compact neighbours in FIRST
    rt=[]
    for q1 in F:
        if q1[2]>4 and q1[5]<6.5 and np.hypot((q1[0]-P[0])*np.cos(.836),q1[1]-P[1])*3600>30:
            x,y=w.wcs_world2pix([q1[:2]],0)[0]
            if 5<x<d.shape[1]-6 and 5<y<d.shape[0]-6: rt.append(d[int(round(y))-3:int(round(y))+4,int(round(x))-3:int(round(x))+4].max()/q1[2])
    out.append((f[3:6],H.header['DATE-OBS'][:10],round(H.header['BMAJ']*3600,2),round(g(P),3),round(e,3),round(A,2),round(ea,2),round(g(SN),3),round(k.max(),3),round(np.hypot(*(np.array(j)-12))*s*3600,1),len(rt),round(np.nanmedian(rt),2),round(np.nanmin(rt),3),round(g(P)/5.54,3)))
c='image date beam peak err ap5 ap5err at_sn max_near dist_max n_nb nb_ratio_med nb_ratio_min this_ratio'.split(); print(' '.join(c)); [print(*o) for o in out]
csv.writer(open('vlass.csv','w')).writerows([c]+out)
