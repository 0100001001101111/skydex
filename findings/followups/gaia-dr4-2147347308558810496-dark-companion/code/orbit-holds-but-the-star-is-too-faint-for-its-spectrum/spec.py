"""Does the star's SDSS spectrum look like normal dwarfs or like the under-bright (metal-poor) dwarfs of the same colour?
Score = chi2 against the mean normal spectrum - chi2 against the mean under-bright one (positive: metal-poor). Slow colour trends are divided out by a smooth curve.
Control: every reference star with noise added to match the target, compared with means that leave it out."""
import numpy as np,pandas as pd
from astropy.io import fits
T0='spec-104529-60423-63050395027177683.fits'; G=np.arange(np.log10(4000),np.log10(9000),1e-4); L=10**G
def rd(f):
    h=fits.open('sp/'+f); t=h[1].data; g=(t['IVAR']>0)&np.isfinite(t['FLUX']); z=float(h[2].data['Z'][0]); return t['LOGLAM'][g].astype(float),t['FLUX'][g].astype(float),t['IVAR'][g].astype(float),z
def grid(l,f,iv,sh=0): return np.interp(G,l-sh,f),np.interp(G,l-sh,iv)
bad=((L>5570)&(L<5590))|((L>6270)&(L<6320))|((L>6860)&(L<6950))|((L>7160)&(L<7350))|((L>7590)&(L<7720))|((L>8100)&(L<8400))|((L>5885)&(L<5900)&False)
x=(G-G.mean())/(np.ptp(G)/2); V=np.polynomial.legendre.legvander(x,10)
def norm(f,w): p=np.linalg.lstsq(V*np.sqrt(w)[:,None],f*np.sqrt(w),rcond=None)[0]; return f/(V@p)
R=pd.read_csv('refs.csv'); S=[]; k=[]
for i,r in R.iterrows():
    l,f,iv,z=rd(r.spec_file)
    if abs(z)>.003: continue
    f,iv=grid(l,f,iv,np.log10(1+z)); S.append((norm(f,np.where(bad,0,1.)),f)); k.append(i)
R=R.loc[k].reset_index(drop=True); N=np.array([s[0] for s in S]); F=np.array([s[1] for s in S]); print('references',R.kind.value_counts().to_dict())
l,f,iv,z=rd(T0); tf,ti=grid(l,f,iv); ti=np.where(bad|(ti<=0),0,ti); sn=np.sqrt(ti)*abs(tf); print('target: signal to noise per pixel, blue 4000-5500 %.1f, red 6500-9000 %.1f'%(np.median(sn[(L<5500)&~bad]),np.median(sn[(L>6500)&~bad])))
SH=range(-6,7)
def chi(y,iv,t):
    b=[]
    for s in SH:
        A=np.roll(t,s)[:,None]*V; W=A*iv[:,None]; H=A.T@W; g=W.T@y; b.append((iv*y*y).sum()-g@np.linalg.solve(H,g))
    j=int(np.argmin(b)); return b[j],SH[j]*69.03
K=R.kind.values
def score(y,iv,skip=None):
    m=lambda c: N[(K==c)&(np.arange(len(K))!=(-1 if skip is None else skip))].mean(0); a=[chi(y,iv,m(c)) for c in('normal','mid','faint')]; return a
if __name__=='__main__':
    for nm,c in(('all',L>0),('blue <5600',L<5600),('red >5600',L>=5600)):
        iv=ti*c; a=score(tf,iv); n=(iv>0).sum(); print(nm,'pixels',n,'chi2 normal %.1f mid %.1f under-bright %.1f'%tuple(q[0] for q in a),'velocity',[round(q[1]) for q in a],'SCORE %.1f'%(a[0][0]-a[2][0]))
        rng=np.random.default_rng(5); o=[]
        for i in range(len(K)):
            scale=(iv*F[i]*tf).sum()/(iv*F[i]**2).sum(); y=F[i]*scale+rng.normal(size=len(G))/np.sqrt(np.where(iv>0,iv,1)); q=score(y,iv,i); o.append(q[0][0]-q[2][0])
        o=np.array(o); A=a[0][0]-a[2][0]
        for t in('normal','mid','faint'): v=o[K==t]; print('   control',t,'score median %.1f (16/84%%: %.1f %.1f, min %.1f, max %.1f); score this low or lower: %d of %d'%(np.median(v),*np.percentile(v,[16,84]),v.min(),v.max(),(v<=A).sum(),len(v)))
        if nm=='all': R.assign(score=o)[['gaia_dr3_source_id','kind','x','fe_h','zgr_fe_h','score']].to_csv('spec_controls.csv',index=False)
