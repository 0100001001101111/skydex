"""Own light curves from the raw images (inner 11 x 11 pixels), not the entry's script. One joint fit per piece of data of: slow changes, sky, image shifts, light of surrounding pixels, and the dip.
usage: lc.py [star letters]  -> dips_<star>.csv (each predicted dip) and scan_<star>.csv (the same measurement at every 20 minutes)"""
import numpy as np,pandas as pd,zipfile,io,sys,os,warnings
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
warnings.filterwarnings('ignore')
P,T0=21.135939,2459793.2006-2457000; SEC=(1,2,28,29,68,69,95,96,103,104,105); mad=lambda a:1.4826*np.nanmedian(np.abs(a-np.nanmedian(a)))
S={'T':(10.72177303,-56.89872649,13.59,7.575,9.785)}
if os.path.exists('stars.csv'):
    for r in pd.read_csv('stars.csv').itertuples(): S[r.n]=(r.ra,r.dec,r.pmRA,r.pmDEC,r.Tmag)
MO=pd.read_csv('src/model.csv'); SH=MO.loss_ppm.values/MO.loss_ppm.max()
def shape(x,c): return sum(np.interp((x+o*c)*24,MO.hours.values,SH,left=0,right=0) for o in(-.4,-.2,0,.2,.4))/5
def load(star,s):
    p=f'tc/{star}_{s}.zip'
    try: Z=zipfile.ZipFile(p); n=[a for a in Z.namelist() if a.endswith('.fits')][0]
    except Exception: return None
    h=fits.open(io.BytesIO(Z.read(n))); d=h[1].data; t=d['TIME'].astype(float); F=d['FLUX'].astype(np.float32); ny=F.shape[1]; k=(ny-11)//2; F=F[:,k:k+11,k:k+11]
    q=(d['QUALITY']==0)&np.isfinite(t)&(t>0)&np.isfinite(F).all((1,2)); t,F=t[q],F[q]; g=np.abs(F).sum((1,2))>0; t,F=t[g],F[g]
    if len(t)<200: return None
    ra,de,pa,pd_,tm=S[star]; yr=(t.mean()-388.5)/365.25; x,y=[float(v) for v in WCS(h[2].header).all_world2pix(ra+(pa if star=='T' else pa*1.)*yr/3.6e6/np.cos(np.radians(de)),de+pd_*yr/3.6e6,0)]
    st=max(1,round(600/86400/np.median(np.diff(t)))); c=np.median(np.diff(t))
    if st>1:                                                       # ten-minute averages, only from neighbouring images
        b=np.floor((t-t[0])/(st*c)+.25).astype(int); u,i,nn=np.unique(b,return_inverse=True,return_counts=True); G=np.zeros((len(u),11,11)); np.add.at(G,i,F); G/=nn[:,None,None]; tt=np.bincount(i,t)/nn; ok=nn>=max(1,st*.6); t,F,c=tt[ok],G[ok],c*st
    return t,F.astype(float),x-k,y-k,c
def prep(star,s,ap=2.6,npc=3,plant=None):
    """returns times, light (1 = normal), helpers (sky, shifts, common trends), good points"""
    q=load(star,s)
    if q is None: return None
    t,F,x,y,c=q; Y,X=np.mgrid[:11,:11]; R=np.hypot(X-x,Y-y); M=np.median(F,0); dk=(R>3.2)&(M<np.percentile(M[R>3.2],45)); f0=(M-np.median(M[dk]))[R<ap].sum()    # the star's own light in the circle, sky taken off
    if f0<.5*10**(-.4*(S[star][4]-20.44)): return None             # star on dead pixels at the edge of the chip
    if plant is not None: F=F-(plant[1]*f0*shape(t-plant[0],c))[:,None,None]*(np.exp(-R**2/(2*.75**2))/np.exp(-R**2/(2*.75**2))[R<ap].sum())
    dark=dk; sky=np.median(F[:,dark]-M[dark],1); sel=R<ap; D=F-M-sky[:,None,None]; f=D[:,sel].sum(1)/f0
    gy,gx=np.gradient(M); core=R<3; A=np.stack([gx[core],gy[core],M[core]],1); sh=(np.linalg.pinv(A)@D[:,core].T).T[:,:2]
    out=(R>3.8); B=D[:,out]; B=B/np.maximum([mad(v) for v in B.T],1e-9); B=np.clip(B-np.median(B,0),-6,6); U,W,V=np.linalg.svd(B-B.mean(0),full_matrices=False); pc=U[:,:npc]*len(t)**.5
    H=np.column_stack([(sky-np.median(sky))/mad(sky),(sh-np.median(sh,0))/np.array([mad(v) for v in sh.T]),pc]); ok=(np.abs(H[:,0])<8)&(np.abs(H[:,1:3])<8).all(1); return t,f,np.clip(H,-10,10),ok,c
def dip(q,c0,half=.9,ret=False):
    """depth of the known shape at time c0, together with a cubic in time (quadratic each side is not used), and the helpers"""
    t,f,H,ok,c=q; g=(np.abs(t-c0)<half)&ok; x=t[g]-c0; m=shape(x,c); inn=np.abs(x)<.0325
    if inn.sum()*c<.6*.065 or (x<-.05).sum()*c<.15 or (x>.05).sum()*c<.15: return None
    z=np.clip(H[g]-np.median(H[g],0),-10,10); A=np.column_stack([-m,np.ones(len(x)),x,x**2,x**3,z]); k=np.ones(len(x),bool)
    for _ in range(4):
        p,*_r=np.linalg.lstsq(A[k],f[g][k],rcond=1e-8); r=f[g]-A@p; s=mad(r[k]); k=(np.abs(r)<4.5*s)|((np.abs(x)<.045)&(r<0)&(np.abs(r)<9*s))
    C=np.linalg.pinv(A[k].T@A[k]); e=(C[0,0]*(r[k]**2).sum()/max(1,k.sum()-A.shape[1]))**.5
    if ret: return x*24,f[g]-A[:,1:]@p[1:],k
    return p[0]*1e6,e*1e6
def one(a):
    star,s,v=a; ap,npc=dict(main=(2.6,3),small=(1.8,3),big=(3.3,3),none=(2.6,0))[v]; q=prep(star,s,ap,npc)
    if q is None: return [],[]
    t=q[0]; D=[]; K=[]; ns=range(int(np.floor((t[0]-T0)/P)),int(np.ceil((t[-1]-T0)/P))+1)
    for tt in np.arange(t[0],t[-1],1/72):
        d=dip(q,tt)
        if d: K.append((star,v,s,tt,*d))
    kk=np.array([(k[3],k[4],k[5]) for k in K]); ph=np.abs((kk[:,0]-T0+P/2)%P-P/2); far=ph>.12; sd=mad(kk[far,1]) if far.sum()>20 else np.nan
    for n in ns:
        c0=T0+n*P
        if t[0]<c0<t[-1]:
            d=dip(q,c0)
            if d:
                z=prep(star,s,ap,npc,(c0-.31,800e-6)); b=dip(z,c0-.31); a0=dip(q,c0-.31); D.append((star,v,s,n,c0,*d,sd,(b[0]-a0[0])/800 if a0 and b else np.nan))
    return D,K
if __name__=='__main__':
    for star in sys.argv[1:] or ['T']:
        J=[(star,s,v) for v in(('main','small','big','none') if star=='T' else ('main',)) for s in SEC]
        with Pool(9) as p: R=p.map(one,J,chunksize=1)
        d=pd.DataFrame([x for r in R for x in r[0]],columns='star version sector cycle t depth formal scatter planted'.split()); k=pd.DataFrame([x for r in R for x in r[1]],columns='star version sector t depth formal'.split())
        d.to_csv(f'dips_{star}.csv',index=False,float_format='%.5f'); k[k.version=='main'].to_csv(f'scan_{star}.csv',index=False,float_format='%.4f')
        if star=='T': print(d[d.version=='main'].round(3).to_string())
        for v,q in d.groupby('version'):
            e=np.maximum(q.formal,q.scatter); w=1/e**2; m=(w*q.depth).sum()/w.sum(); print(star,v,len(q),'dips: %.0f+-%.0f ppm (%.1f sigma), chi2 %.1f, planted 800 ppm come back at %.2f'%(m,w.sum()**-.5,m*w.sum()**.5,(w*(q.depth-m)**2).sum(),q.planted.median()))
