"""Own TESS light curves: depth and length of eclipses A and B sector by sector, folded on the measured/model dates"""
import io,zipfile,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ProcessPoolExecutor as PE
from gaia_ecl import times,V
import sys
def lc(s,r=1.5):
    z=zipfile.ZipFile('tc/s%d.zip'%s); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; F=d['FLUX'].astype(float); t=np.array(d['TIME'],float); x,y=WCS(h[2].header).all_world2pix([[121.042507,-59.417229]],0)[0]; ok=np.isfinite(t)&(d['QUALITY']==0)&np.isfinite(F).all((1,2)); t,F=t[ok],F[ok]
    Y,X=np.indices(F.shape[1:]); D=np.hypot(X-x,Y-y); med=np.median(F,0); bm=(D>3)&(med<np.percentile(med[D>3],30)); bg=np.median(F[:,bm],1); f=(F-bg[:,None,None])[:,D<r].sum(1); n=max(1,int(round(1700/(np.median(np.diff(t))*86400)))); m=len(t)//n*n
    T=t[:m].reshape(-1,n).mean(1); G=np.median(f[:m].reshape(-1,n),1); return T,G,np.median(med[D<r].sum()-np.median(med[bm])*(D<r).sum())
def flux(G): return 10**(-.4*(G-20.44))   # electrons per second
def one(s):
    T,G,_=lc(s); E=times(V); x=np.array([[u-e[np.argmin(abs(e-u))] for u in T] for e in E]); out=(abs(x)>.2).all(0); o=[]
    q=G.copy()
    for i,u in enumerate(T):
        k=out&(abs(T-u)<.7); q[i]=G[i]-np.median(G[k]) if k.sum()>8 else np.nan
    return s,T,q,x
if __name__=='__main__':
    with PE(9) as ex: R=list(ex.map(one,[7,8,9,10,35,36,37,61,62,63,64,88,89,90,95]))
    ref=flux(15.79-.72)  # Tmag about G - 0.72 for this colour, zero point 20.44
    P=[]
    for yr,ss in ((2019,(7,8,9,10)),(2021,(35,36,37)),(2023,(61,62,63,64)),(2025,(88,89,90,95))):
        for i,n in enumerate('01'):
            X=np.concatenate([r[3][i] for r in R if r[0] in ss]); Y=np.concatenate([r[2] for r in R if r[0] in ss])/ref; k=np.isfinite(Y); X,Y=X[k],Y[k]; sg=1.4826*np.median(abs(Y[abs(X)>.2])); b=np.arange(-.2,.201,.04); c=[np.median(Y[(X>=u)&(X<u+.04)]) for u in b[:-1]]; mid=Y[abs(X)<.025]
            print(yr,'list',n,'noise %.3f'%sg,'middle %.4f +- %.4f (%d)'%(np.median(mid),1.25*sg/len(mid)**.5,len(mid)),'profile per 58 min',np.round(c,3)); P+= [(yr,n,round(u+.02,2),round(v,4)) for u,v in zip(b,c)]
    pd.DataFrame(P,columns='year list day loss'.split()).to_csv('tess_profile.csv',index=False)
