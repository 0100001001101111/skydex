"""Own TESS light curves, one method for all 32 sectors: light lost around each predicted eclipse in a circle, in units of the star's expected flux (TESS magnitude from Gaia), so neighbours do not matter."""
import io,zipfile,glob,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ProcessPoolExecutor as PE
c=.7463913; TM=13.139118-.00522555*c**3+.0891337*c**2-.633923*c+.0324473; REF=10**(-.4*(TM-20.44))
O=pd.read_csv('ent/toi5013_timing_oc.csv'); P,T0=np.polyfit(O.epoch,O.t_mid_bjd-2457000,1,w=1/O.sigma_t_days)
def one(a):
    s,r=a; z=zipfile.ZipFile('tc/s%d.zip'%s); out=[]
    for nm in z.namelist():
        h=fits.open(io.BytesIO(z.read(nm))); d=h[1].data; F=d['FLUX'].astype(float); t=np.array(d['TIME'],float); x,y=WCS(h[2].header).all_world2pix([[123.63284,-72.245003]],0)[0]; ok=np.isfinite(t)&(d['QUALITY']==0)&np.isfinite(F).all((1,2)); t,F=t[ok],F[ok]
        if len(t)<200 or not(1.6<x<10.4 and 1.6<y<10.4) or np.median(F)<=1: continue   # sector 96: the star is off the detector
        Y,X=np.indices(F.shape[1:]); D=np.hypot(X-x,Y-y); med=np.median(F,0); bm=(D>4)&(med<np.percentile(med[D>4],35)); bg=np.median(F[:,bm],1); g=(F-bg[:,None,None])[:,D<r].sum(1); cad=np.median(np.diff(t)); out.append(pd.DataFrame(dict(t=t,f=g/REF,s=s,cad=cad)))
    return pd.concat(out) if out else None
def events(L,ph=0.,half=.35,inn=.09,per=None,t0=None):
    """window around every eclipse (phase ph), straight line through the outside; returns rows time-from-middle, lost light, noise, epoch, sector"""
    per=per or P; t0=T0 if t0 is None else t0; o=[]
    for s,g in L.groupby('s'):
        t=g.t.values; f=g.f.values
        for n in range(int((t.min()-t0)/per)-1,int((t.max()-t0)/per)+2):
            u=t-t0-(n+ph)*per; k=abs(u)<half
            if k.sum()<12: continue
            u,v=u[k],f[k]; q=abs(u)>inn
            if (u[q]<0).sum()<4 or (u[q]>0).sum()<4 or (~q).sum()<.6*2*inn/g.cad.iloc[0]: continue
            c=np.polyfit(u[q],v[q],1); w=v-np.polyval(c,u); sd=1.4826*np.median(abs(w[q])); 
            if sd*np.sqrt(g.cad.iloc[0]/.0208)>.012: continue
            o.append(np.c_[u,w,np.full(len(u),sd),np.full(len(u),n),np.full(len(u),s)])
    return np.vstack(o)
def season(s): return 2019 if s<14 else 2021 if s<40 else 2023 if s<70 else 2025 if s<94 else 2026
if __name__=='__main__':
    print('TESS magnitude %.2f, period %.6f, T0 BJD-2457000 %.4f'%(TM,P,T0)); S=[int(f[4:-4]) for f in glob.glob('tc/s*.zip')]; S.sort()
    for r in (1.5,2.5):
        with PE(8) as ex: L=pd.concat([x for x in ex.map(one,[(s,r) for s in S]) if x is not None])
        if r==2.5: L.to_pickle('lc.pkl')
        for ph,nm in ((0,'main eclipse'),(.5,'half a period later'),(.25,'control 0.25'),(.75,'control 0.75')):
            A=events(L,ph); y=np.array([season(q) for q in A[:,4]]); o=[]
            for yy in (2019,2021,2023,2025,2026):
                m=(y==yy)&(abs(A[:,0])<.03); w=1/A[m,2]**2; e=[np.average(A[m&(A[:,3]==n),1],weights=1/A[m&(A[:,3]==n),2]**2) for n in np.unique(A[m,3])]; o.append('%d: %.2f+-%.2f (%d)'%(yy,-100*np.median(e),100*1.2533*1.4826*np.median(abs(np.array(e)-np.median(e)))/np.sqrt(len(e)),len(e)))
            print('circle %.1f px, %-20s median of single eclipses, percent lost within 0.72 h of the middle: '%(r,nm),' | '.join(o))
