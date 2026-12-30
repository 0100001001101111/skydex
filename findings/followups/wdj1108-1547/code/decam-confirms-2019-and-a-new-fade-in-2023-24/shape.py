"""DECam: is the star whole in each exposure? Mask values under it, its concentration against field stars, and the leftover after subtracting a bright-star profile"""
import os
exec(open('dphot.py').read().split("if __name__")[0]); d=pd.read_csv('dphot.csv')
def stamp(a,W,r,y): x,z=[float(v) for v in W.all_world2pix(r.ra+r.pmra*y/3.6e6/c,r.dec+r.pmdec*y/3.6e6,0)]; j,i=int(round(x)),int(round(z)); return x,z,j,i
from scipy.ndimage import shift
from scipy.optimize import least_squares
T=N[N.source_id==S].iloc[0]
for f in sorted(glob.glob('dw/cut/A_*_img.fits')):
    k=f.split('/')[-1][2:-9]; H=fits.getheader(f); a=fits.getdata(f).astype(float); W=WCS(H); y=(H['P_MJD-OB']-51544.5)/365.25-17.5; mf=f.replace('_img','_msk'); m=fits.getdata(mf) if os.path.exists(mf) else None
    x,z,j,i=stamp(a,W,T,y); mv='no mask' if m is None else dict(zip(*[v.tolist() for v in np.unique(m[max(0,i-6):i+7,max(0,j-6):j+7],return_counts=True)]))
    q=d[d.f==k]; s=q[q.sid==S]; o=q[(q.sid!=S)&(q.bad==0)&q.G.between(17.5,20)]
    if not len(s) or len(o)<6: print(k,'star not measured',mv,q[q.sid==S].shape); continue
    con=lambda v:-2.5*np.log10(v.f0/v.f2)
    # template from the field stars 17.3-19, scaled fit to the star
    def cut(r):
        x,z,j,i=stamp(a,W,r,y); s=a[i-12:i+13,j-12:j+13].copy()
        if s.shape!=(25,25) or not np.isfinite(s).all(): return None
        q=np.hypot(*(np.indices(s.shape)-12)); s-=np.median(s[q>10]); u,v=12.,12.; ii,jj=np.indices(s.shape)
        for _ in range(5): w=np.exp(-((jj-u)**2+(ii-v)**2)/2/2.2**2)*s; u,v=(w*jj).sum()/w.sum(),(w*ii).sum()/w.sum()
        return shift(s,(12-v,12-u),order=3) if np.hypot(u-12,v-12)<4 else None
    L=[cut(r) for r in N[N.iso&N.G.between(17.3,19.3)&(N.source_id!=S)].fillna({'pmra':0,'pmdec':0}).itertuples()]; L=[l/l[8:17,8:17].sum() for l in L if l is not None and l[8:17,8:17].sum()>3000]; P0=np.median(L,axis=0); t=cut(T); q=np.hypot(*(np.indices((25,25))-12)); n=q<5.5; sd=1.48*np.median(abs(t[q>9]-np.median(t[q>9])))
    A=(t[n]*P0[n]).sum()/(P0[n]**2).sum(); res=t-A*P0; chi=((res[n]/np.hypot(sd,.05*A*P0[n]))**2).mean(); co=con(o); print('%-26s mask %s | concentration star %.3f, field %.3f+-%.3f | centre pixels star/profile %.2f | misfit %.1f'%(k,mv,con(s).iloc[0],co.median(),1.48*(co-co.median()).abs().median(),t[11:14,11:14].sum()/(A*P0[11:14,11:14].sum()),chi))
