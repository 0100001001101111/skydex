"""Depth of both pairs in TESS. The shapes and the clock come from OGLE; only their size is fitted, as lost light in electrons per second, so blended neighbours do not matter.
Errors: the same fit with the clock moved to wrong moments. python3 tess.py 12857"""
import sys,glob,re,numpy as np
import timing as T
from astropy.io import fits
from multiprocessing import Pool
N=T.N; b0,t0,y0=T.load(); ref=np.char.startswith(b0,'ogle')&(t0>T.S['ref'][0])&(t0<T.S['ref'][1]); a,b=T.shapes(t0[ref],y0[ref]); G0={'12857':16.50,'20045':14.81}[N]; F0=10**(.4*(20.44-G0)); fa,fb=1-10**(-.4*a),1-10**(-.4*b); AP=.75
def cut(f):
    h=fits.open(f); d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY']); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); return t[ok]+7000,F[ok]
PL=[float(x) for x in sys.argv[2:4]] or [0,0]   # planted depths, shifted by a quarter orbit
def one(f):
    s=int(re.search(r'tc_\d+_(\d+)',f)[1]); t,F=cut(f); b=np.floor(t*24).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); C=np.array([np.bincount(i,F[:,r,c]) for r in range(9) for c in range(9)]).T/n[:,None]; t=np.bincount(i,t)/n; g=n>=.5*np.median(n); t,C=t[g],C[g]
    if len(t)<200: return None
    y,x=np.mgrid[:9,:9]-4; ap=(np.abs(x)<=1)&(np.abs(y)<=1); Y=C[:,ap.ravel()].sum(1); Y=Y-F0*AP*(PL[0]*np.interp((t/T.PA-.25)%1,T.G,fa,period=1)+PL[1]*np.interp((t/T.PB-.25)%1,T.G,fb,period=1)); m=np.median(C,0); bg=np.median(C[:,(m<np.percentile(m,30))],1); 
    k=np.abs(bg-np.median(bg))<4*1.4826*np.median(np.abs(bg-np.median(bg)))+3; t,C,Y,bg=t[k],C[k],Y[k],bg[k]
    if len(t)<200 or (C[:,ap.ravel()].std(0)==0).any(): return None   # star off the chip or almost no light
    out=C[:,((np.abs(x)>=3)|(np.abs(y)>=3)).ravel()]; out=out[:,out.std(0)>0]; out=out-out.mean(0); U,S,_=np.linalg.svd(out/out.std(0),full_matrices=False); PC=U[:,:3]
    kn=np.arange(t[0],t[-1],1.3); H=np.clip(1-np.abs(t[:,None]-kn[None])/1.3,0,None); H=H[:,H.sum(0)>3]; X=np.c_[H,PC]
    def fit(da,db):
        M=np.c_[X,-F0*AP*np.interp((t-da)/T.PA%1,T.G,fa,period=1),-F0*AP*np.interp((t-db)/T.PB%1,T.G,fb,period=1)]; w=np.ones(len(t))
        for _ in range(6): c=np.linalg.lstsq(M*w[:,None],Y*w,rcond=1e-8)[0]; r=Y-M@c; sd=1.4826*np.median(np.abs(r)); w=1/np.sqrt(1+(r/2/sd)**2)
        return c[-2],c[-1],sd
    A,B,sd=fit(0,0) if max(PL)==0 else (fit(.25*T.PA,0)[0],fit(0,.25*T.PB)[1],fit(0,0)[2]); late=max((fit(d*T.PA,0)[0],d*T.PA*1440) for d in np.arange(-.03,.031,.01)); g=np.random.default_rng(s); ZA=[fit(d,0)[0] for d in g.uniform(.17,.33,20)*T.PA]; ZB=[fit(0,d)[1] for d in np.r_[g.uniform(.12,.4,10),g.uniform(.6,.88,10)]*T.PB]
    return s,1995.8+np.median(t)/365.25,len(t),A,np.std(ZA),B,np.std(ZB),sd,np.mean(ZA),np.mean(ZB),100*late[0],late[1]
if __name__=='__main__':
    with Pool(8) as p: R=sorted(r for r in p.map(one,sorted(glob.glob(f'd/tc_{N}_*/*.fits'))) if r)
    R=np.array(R); print(N,'expected full light %.0f e/s'%F0)
    for r in R:
        if r[7]<.5: continue
        print('S%02d %.1f n %d A %.0f+-%.0f%% B %.0f+-%.0f%% scatter %.1f e/s; A with free shift of up to 1.5 h or less: %.0f%%'%(r[0],r[1],r[2],100*r[3],100*r[4],100*r[5],100*r[6],r[7],r[10]))
    R=R[R[:,7]>.5]; lim=dict([('12857',2.8),('20045',5.2)])[N]; print('sectors kept: scatter below %.1f e/s:'%lim,(R[:,7]<lim).sum(),'of',len(R))
    if max(PL)==0: np.savetxt(f'tess_{N}.csv',R,fmt='%.4f',delimiter=',',header='sector,year,n,A,eA,B,eB,scatter,wrongA,wrongB,bestA,bestshift',comments='')
    R=R[R[:,7]<lim]
    for lo,hi in ((2018,2020),(2020.4,2021.6),(2022.8,2024),(2024.8,2025.42),(2025.42,2026.9)):
        k=(R[:,1]>=lo)&(R[:,1]<hi)
        if not k.any(): continue
        o=[]
        for j in (3,5): v,e=R[k,j],R[k,j+1]; w=1/(e**2+.0025); m=(w*v).sum()/w.sum(); o+= [100*m,100*max(w.sum()**-.5,v.std(ddof=1)/k.sum()**.5 if k.sum()>1 else 0)]
        print('years %.1f-%.1f, %d sectors: A %.0f+-%.0f%% B %.0f+-%.0f%%, B/A %.2f'%(lo,hi,k.sum(),*o,o[2]/o[0]))
