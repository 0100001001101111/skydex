"""Raw pixels of TOI-4844: size of each dip in electrons per second, true depth, and where the lost light sits"""
import glob,numpy as np,warnings,re
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
warnings.filterwarnings('ignore'); T0,P,D=2964.125957119,4.542499202,2.92/24
ZP={}; 
S={'target':(119.174758,-42.963110,12.5368),'east':(119.18525,-42.96463,14.541),'west':(119.15737,-42.96401,9.182)}
import pandas as pd
g=pd.concat([pd.read_csv(f) for f in glob.glob('gn_*.csv')]); 
def near(sep_pa):
    s,pa=sep_pa; return 119.174758+s*np.sin(np.radians(pa))/3600/np.cos(np.radians(42.963)),-42.963110+s*np.cos(np.radians(pa))/3600
S['east']=(*near((28.08,101.23)),14.541); S['west']=(*near((45.73,266.07)),9.182)
rng=np.random.default_rng(2); allv={k:[] for k in S}; tot=[]
for f in sorted(glob.glob('tp/*_tp.fits')):
    h=fits.open(f); d=h[1].data; s=h[0].header['SECTOR']; ap=(h[2].data&2)>0; lc=fits.open(glob.glob('tp/*s%04d-0*_lc.fits'%s)[0]); fl=lc[1].header['FLFRCSAP']; cr=lc[1].header['CROWDSAP']
    ok=(d['QUALITY']==0)&np.isfinite(d['TIME']); t=d['TIME'][ok]; F=d['FLUX'][ok].astype(float); w=WCS(h[2].header); sap=np.nansum(F[:,ap],1); E=np.round((t-T0)/P); x=t-T0-E*P; dep=[]; im=[]; null=[]
    for e in np.unique(E):
        for off,store in ((0,'d'),(.5,'n')):
            u=t-T0-(e+(off if off else 0))*P; a=abs(u)<.3*D; b=(abs(u)>.8*D)&(abs(u)<1.9*D)
            if a.sum()<50 or (b&(u<0)).sum()<70 or (b&(u>0)).sum()<70: continue
            y=sap[b]; A=np.vander(u[b],2); k=np.ones(b.sum(),bool)
            for _ in range(3): c=np.linalg.lstsq(A[k],y[k],rcond=None)[0]; r=y-A@c; k=abs(r)<4*1.4826*np.median(abs(r))
            v=np.median((np.vander(u[a],2)@c)-sap[a]); 
            if store=='n': null.append(v); continue
            dep.append(v); C=np.linalg.lstsq(A[k],F[b][k].reshape(k.sum(),-1),rcond=None)[0]; im.append(((np.vander(u[a],2)@C).mean(0)-np.nanmean(F[a].reshape(a.sum(),-1),0)).reshape(ap.shape))
    dep=np.array(dep); im=np.array(im); m=np.nanmean(im,0); ny,nx=ap.shape; Y,X=np.mgrid[:ny,:nx]
    pos={k:w.all_world2pix(v[0],v[1],0) for k,v in S.items()}; cx,cy=pos['target']; box=np.hypot(X-cx,Y-cy)<3.6
    def cen(m):
        # round star image of free place, free width, flat background
        q=least_squares(lambda p:((p[0]*np.exp(-((X-p[1])**2+(Y-p[2])**2)/2/p[3]**2)+p[4]-m)[box&np.isfinite(m)]),[np.nanmax(m),cx,cy,.8,0],bounds=([0,cx-3,cy-3,.5,-9e3],[1e5,cx+3,cy+3,1.6,9e3])).x; return q[1],q[2]
    c=cen(m); B=[cen(np.nanmean(im[rng.integers(0,len(im),len(im))],0)) for _ in range(200)]; e=np.std(B,0); R=pos
    dist={k:21*np.hypot(c[0]-v[0],c[1]-v[1]) for k,v in pos.items()}
    zp=15900.; want=zp*10**(-.4*(12.5368-10))*fl; base=np.median(sap); share=want/base
    print('S%d: %d dips  loss %.1f +- %.1f e/s (halfway between dips %+.1f +- %.1f)  aperture light %.0f  share header %.3f, from brightness %.3f'%(s,len(dep),dep.mean(),dep.std(ddof=1)/len(dep)**.5,np.mean(null),np.std(null,ddof=1)/len(null)**.5,base,cr,share))
    print('     depth with header share %.2f%%, with brightness share %.2f +- %.2f%%;  lost light %s arcsec from target, %s east star, %s west star; own error %.0f'%(100*dep.mean()/base/cr,100*dep.mean()/want,100*dep.std(ddof=1)/len(dep)**.5/want,*['%.0f'%dist[k] for k in S],21*np.hypot(*e)/2**.5))
    tot.append((s,100*dep.mean()/base/cr,100*dep.mean()/want,100*dep.std(ddof=1)/len(dep)**.5/want,len(dep)))
a=np.array(tot); w=1/a[:,3]**2; print('mean corrected depth %.2f +- %.2f%%, chi2 %.1f for %d'%((a[:,2]*w).sum()/w.sum(),w.sum()**-.5,(((a[:,2]-(a[:,2]*w).sum()/w.sum())**2)*w).sum(),len(a)-1))
open('p_hdr.csv','w').write('sector,depth\n'+''.join('%d,%.3f\n'%(q[0],q[1]) for q in a)); open('p_cor.csv','w').write('sector,depth\n'+''.join('%d,%.3f\n'%(q[0],q[2]) for q in a))
