"""SPHEREx, 3.0-5.05 micron: where is the extra light? For each trial place one point of light is fitted in all exposures of a visit after the quiet picture (star + neighbour 4.4 arcsec west, with the light measured in the quiet visits) is taken off"""
import glob,numpy as np,pandas as pd
from sphot import *
Z=pd.read_csv('spec.csv'); qf=lambda l:np.interp(l,Z.um,Z.quiet); G=np.arange(-9,9.1,1.); NB=np.array([-4.24,1.19]) # neighbour east, north
def work(f):
    h=fits.open(f,memmap=False); H=h[1].header; t=H['MJD-AVG']; im=h[1].data.astype(float); ny,nx=im.shape; w=WCS(H); x,y=w.all_world2pix(C[:,0],C[:,1],0); wa=WCS(H,fobj=h,key='W'); wa.sip=None; lam=float(wa.wcs_pix2world([[x[0],y[0]]],0)[0][0])
    if not 3.0<lam<5.05: return None
    E=h['EPSF'].data; j=int(np.argmin(np.hypot(E['XCENTER']-(x[0]-(H['CRPIX1A']-1)),E['YCENTER']-(y[0]-(H['CRPIX2A']-1))))); p=E['EPSF'][j].astype(float); p=p/p.sum()*25; v=h['VARIANCE'].data; bad=~np.isfinite(im)|~(v>0)|((h['FLAGS'].data&B)>0); yy,xx=np.mgrid[:ny,:nx]; u,z=x[0],y[0]
    if not(4<u<nx-5 and 4<z<ny-5): return None
    n=(np.hypot(xx-u,yy-z)<6.5)&~bad; a,b=int(round(z)),int(round(u))
    if n.sum()<80 or bad[a-1:a+2,b-1:b+2].any(): return None
    o=[k for k in range(1,len(C)) if C[k,4]>5 and np.hypot(x[k]-u,y[k]-z)<9]; s=np.sqrt(v[n]+(.02*np.clip(im[n]-np.median(im[n]),0,None))**2); bb=[shape(p,xx[n],yy[n],x[k],y[k]) for k in o]+[np.ones(n.sum()),(xx[n]-u)/8,(yy[n]-z)/8]
    def at(e,nn): q=w.all_world2pix(RA+e/3600/c,DEC+nn/3600,0); return shape(p,xx[n],yy[n],float(q[0]),float(q[1]))
    D=im[n]-qf(lam)/PX*(.7*at(0,0)+.3*at(*NB)); A0=np.array(bb).T/s[:,None]; Q,_=np.linalg.qr(A0); d0=D/s; d0=d0-Q@(Q.T@d0); r=np.zeros((len(G),len(G),2))
    for i,n_ in enumerate(G):
        for k,e in enumerate(G): m=at(e,n_)/s; m=m-Q@(Q.T@m); r[i,k]=(m@d0,m@m)
    return t,r
if __name__=='__main__':
    with Pool(9) as P: R=[r for r in P.map(work,sorted(glob.glob('sp/*.fits')),chunksize=4) if r]
    rng=np.random.default_rng(1)
    def best(L):
        S=sum(r for _,r in L); g=S[...,0].clip(0)**2/S[...,1]; i,k=np.unravel_index(g.argmax(),g.shape); return G[k],G[i],S[i,k,0]/S[i,k,1]*PX,g
    for nm,L in(('Apr-May 2025',[r for r in R if r[0]<60830]),('Sep-Nov 2026',[r for r in R if r[0]>61250])):
        e,n,f,g=best(L); bs=np.array([best([L[i] for i in rng.integers(0,len(L),len(L))])[:2] for _ in range(300)]); z=lambda a,b:g[np.abs(G-b).argmin(),np.abs(G-a).argmin()]
        print('%s, %d exposures: extra %.2f mJy, %.0f+-%.1f arcsec east and %.0f+-%.1f north of the star; the place of the neighbour is worse than the star by chi2 %.0f'%(nm,len(L),f,e,bs[:,0].std(),n,bs[:,1].std(),z(0,0)-z(-4,1)))
