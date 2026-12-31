"""TESS size of the known eclipses, sector by sector, as % of the size in the reference years. Shape and clock from the ground; only the size is fitted, in electrons/s.
python3 tess.py 26996 [planted size]"""
import sys,glob,re,numpy as np,lc
from astropy.io import fits
from multiprocessing import Pool
N=sys.argv[1]; PL=float(sys.argv[2]) if len(sys.argv)>2 else 0
if N=='01431': P,T0,G0=1.6353283,10000.7513,17.96
else:
    sys.argv=['x',N]; import scale as sc; P,T0=sc.P[1],sc.P[0]; G0={'01166':16.51,'26996':17.95}[N]
gr=(np.arange(400)+.5)/400
if N=='01431':
    t,y,e=lc.ogle(N); p=((t-T0)/P)%1; y=y-np.median(y[(np.abs(p-.25)<.1)|(np.abs(p-.75)<.1)]); sh=np.array([np.median(y[np.abs((p-g+.5)%1-.5)<.012]) for g in gr]); sh=np.where(sh<.012,0,sh)
else: sh=sc.shape(T0+gr*P,0)
F0=10**(.4*(20.44-G0)); f=1-10**(-.4*sh); f1=np.where((gr<.2)|(gr>.8),f,0); f2=f-f1; AP=.75
def cut(fn):
    d=fits.open(fn)[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); return t[ok]+7000,F[ok]
def one(fn):
    s=int(re.search(r'tc_\d+_(\d+)',fn)[1]); t,F=cut(fn); b=np.floor(t*24).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); C=np.array([np.bincount(i,F[:,r,c]) for r in range(9) for c in range(9)]).T/n[:,None]; t=np.bincount(i,t)/n; k=n>=.5*np.median(n); t,C=t[k],C[k]
    if len(t)<200: return None
    y,x=np.mgrid[:9,:9]-4; ap=(np.abs(x)<=1)&(np.abs(y)<=1); Y=C[:,ap.ravel()].sum(1)-F0*AP*PL*np.interp(((t-T0)/P-.25)%1,gr,f,period=1); m=np.median(C,0); bg=np.median(C[:,(m<np.percentile(m,30))],1)
    k=np.abs(bg-np.median(bg))<4*1.4826*np.median(np.abs(bg-np.median(bg)))+3; t,C,Y=t[k],C[k],Y[k]
    if len(t)<200 or (C[:,ap.ravel()].std(0)==0).any(): return None
    out=C[:,((np.abs(x)>=3)|(np.abs(y)>=3)).ravel()]; out=out[:,out.std(0)>0]; out=out-out.mean(0); U=np.linalg.svd(out/out.std(0),full_matrices=False)[0][:,:3]
    kn=np.arange(t[0],t[-1],1.3); H=np.clip(1-np.abs(t[:,None]-kn[None])/1.3,0,None); H=H[:,H.sum(0)>3]; X=np.c_[H,U]
    def fit(d,both):
        z=((t-T0)/P-d)%1; cols=[np.interp(z,gr,f,period=1)] if both else [np.interp(z,gr,f1,period=1),np.interp(z,gr,f2,period=1)]; M=np.c_[X,-F0*AP*np.array(cols).T]; w=np.ones(len(t))
        for _ in range(6): c=np.linalg.lstsq(M*w[:,None],Y*w,rcond=1e-8)[0]; r=Y-M@c; sd=1.4826*np.median(np.abs(r)); w=1/np.sqrt(1+(r/2/sd)**2)
        return np.r_[c[-len(cols):],sd]
    d0=.25 if PL else 0; A,sd=fit(d0,1); B,C2,_=fit(d0,0); g=np.random.default_rng(s); W=[fit(d,1)[0] for d in np.r_[g.uniform(.12,.4,12),g.uniform(.6,.88,12)]]; return s,1995.8+np.median(t)/365.25,len(t),A,np.std(W),B,C2,sd,np.mean(W)
if __name__=='__main__':
    with Pool(4) as p: R=np.array(sorted(r for r in p.map(one,sorted(glob.glob(f'd/tc_{N}_*/*.fits'))) if r))
    md=np.median(R[:,7]); k=(R[:,7]<2*md)&(R[:,7]>.3*md); print(N,'planted %.0f%%'%(100*PL),'full light %.1f e/s, median scatter %.2f; sectors kept %d of %d'%(F0,md,k.sum(),len(R)),'dropped',R[~k,0].astype(int))
    if not PL: np.savetxt(f'tess_{N}.csv',R,fmt='%.4f',delimiter=',',header='sector,year,n,size,err,primary,secondary,scatter,wrong',comments='')
    R=R[k]; z=np.std(R[:,8])
    for lo,hi in ((2018,2019.7),(2020,2021.7),(2022.8,2024),(2024.8,2027),(2018,2027)):
        q=(R[:,1]>=lo)&(R[:,1]<hi)
        if q.sum()<2: continue
        v,e=R[q,3],R[q,4]; w=1/e**2; a=(w*v).sum()/w.sum(); er=max(w.sum()**-.5,v.std(ddof=1)/q.sum()**.5); pr=[(R[q,j].mean(),R[q,j].std(ddof=1)/q.sum()**.5) for j in (5,6)]
        print('  %.1f-%.1f %2d sectors: size %.0f+-%.0f%%; primary %.0f+-%.0f%% secondary %.0f+-%.0f%%; wrong clock %.0f%%'%(lo,hi,q.sum(),100*a,100*er,*[100*x for q2 in pr for x in q2],100*(w*R[q,8]).sum()/w.sum()))
