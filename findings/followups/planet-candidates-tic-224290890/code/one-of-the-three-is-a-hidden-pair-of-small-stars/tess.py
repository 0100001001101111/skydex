"""Own TESS light from the raw full-frame images (TESScut), without the TGLC light curves: 'lost electrons' in apertures around the star, local background from the darkest pixels, dip fitted event by event against 7 hours on each side. Difference images: the place of the lost light. -> tess_<X>.npz"""
import numpy as np,pandas as pd,glob,sys,warnings
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
warnings.simplefilter('ignore')
C=pd.read_csv('entry/candidates.csv').set_index('tic'); K={'A':224290890,'B':377390231,'C':82202335}
def one(f):
    k=f[3]; tic=K[k]; c=C.loc[tic]; h=fits.open(f); d=h[1].data; w=WCS(h[2].header); ok=(d['QUALITY']==0)&np.isfinite(d['FLUX'].sum((1,2))); t=d['TIME'][ok]; F=d['FLUX'][ok].astype(float); x,y=w.all_world2pix(c.ra_deg,c.dec_deg,0)
    b=int(max(1,round(1/144/np.median(np.diff(t))))); n=len(t)//b*b; 
    g=np.floor(t*144).astype(int); u,inv,cn=np.unique(g,return_inverse=True,return_counts=True)
    G=np.zeros((len(u),)+F.shape[1:]); np.add.at(G,inv,F); G/=cn[:,None,None]; T=np.bincount(inv,t)/cn
    m=np.median(G,0); dark=m<np.percentile(m,25); G=G-np.median(G[:,dark],1)[:,None,None]
    yy,xx=np.mgrid[:F.shape[1],:F.shape[2]]; r=np.hypot(xx-x,yy-y); out={}
    P,T0=c.period_d,c.t0_bjd_tdb-2457000; ph=((T-T0+P/2)%P-P/2)*24; E=np.round((T-T0)/P)
    dur=c.duration_h; I=np.zeros(F.shape[1:]); V=np.zeros(F.shape[1:]); nd=0
    for e in np.unique(E):
        i=(E==e)&(abs(ph)<dur*.35); o=(E==e)&(abs(ph)>dur*.65)&(abs(ph)<dur*.65+4)
        if i.sum()<3 or (o&(ph<0)).sum()<6 or (o&(ph>0)).sum()<6: continue
        A=np.c_[np.ones(o.sum()),ph[o]]; q=np.linalg.lstsq(A,G[o].reshape(o.sum(),-1),rcond=None)[0]; base=np.c_[np.ones(i.sum()),ph[i]]@q; res=G[o].reshape(o.sum(),-1)-A@q
        D=(base-G[i].reshape(i.sum(),-1)).mean(0); s=res.std(0)/i.sum()**.5*1.2; I+=D.reshape(I.shape); V+=s.reshape(I.shape)**2; nd+=1
    ap={R:G[:,r<R].sum(1) for R in (1.5,2.1,3.0)}
    return dict(f=f,k=k,sec=int(f[5:7]),t=T,ap=ap,ph=ph,E=E,x=float(x),y=float(y),I=I/max(nd,1),V=V/max(nd,1)**2,nd=nd,m=m,wcs=h[2].header.tostring())
if __name__=='__main__':
    import pickle
    fs=[f for f in sorted(glob.glob('tc/*.fits'))]
    with Pool(6) as p: R=p.map(one,fs)
    pickle.dump(R,open('tess.pkl','wb'))
    for r in R: print(r['f'],'pixel %.2f %.2f'%(r['x'],r['y']),'dips',r['nd'],'lost %.0f e/s in 2 px'%r['I'][np.hypot(*(np.mgrid[:15,:15]-np.array([r['y'],r['x']])[:,None,None]))<2.1].sum(),'median flux %.0f'%np.median(r['ap'][2.1]))
