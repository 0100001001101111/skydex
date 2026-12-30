"""Neighbour stars: is the parallax from my reduction the same as Gaia's? Then the target's orbit planted in their data (single run per star)."""
import sys,glob,os,numpy as np,pandas as pd,red,post
from multiprocessing import Pool
N=pd.read_csv('near.csv').set_index('source_id'); q0=post.gaia0(); q0[3]=3.84; q0[0]=np.log(1915/365.25); q0[1]=.602
def one(p):
    i=int(os.path.basename(p)[:-4])
    if i==int(post.S) or i not in N.index: return None
    d,_=red.load(p); F=post.Fit(d); h=F.H@d['y']; r=d['y']-F.X@h; c=(r*r*F.w).sum()/(len(r)-5)
    if len(r)<50 or c>2: return (i,len(r),c,h[2],N.parallax[i])
    e=dict(d); e['y']=d['y']+post.orb(d,q0[None])[0]+(.94-h[2])*d['f']; G=post.Fit(e); st=q0.copy(); st[0]+=.15; C=G.run(st,n=4000,W=60,seed=2); rng=np.random.default_rng(1); q=C[rng.integers(0,len(C),4000)]; w=G.plx(q,rng); P=np.exp(q[:,0])
    return (i,len(r),c,h[2],N.parallax[i],np.median(P)*365.25,np.median(q[:,3]),np.median(w),w.std(),*np.percentile(post.m2((q[:,3]/w)**3/P**2,np.full(len(q),.64)),[2.5,50,97.5]))
if __name__=='__main__':
    with Pool(9) as p: R=[x for x in p.imap_unordered(one,glob.glob('ep/*.csv')) if x]
    pd.DataFrame(R,columns='id visits chi2 plx gaia_plx P a plx_fit plx_sd m_lo m m_hi'.split()).to_csv('neigh94.csv',index=False)
    R=pd.read_csv('neigh94.csv'); print('stars',len(R),'planted',R.P.notna().sum()); x=(R.plx-R.gaia_plx)[R.chi2<2]; print('my parallax - Gaia: median %.3f, scatter %.3f, largest %.3f'%(x.median(),1.4826*(x-x.median()).abs().median(),x.abs().max()))
    k=R.dropna(); true=post.m2(np.array([(3.84/.94)**3/(1915/365.25)**2]),.64)[0]; y=k.plx_fit-.94
    print('planted parallax 0.94: returned median %.3f scatter %.3f range %.3f to %.3f, quoted error %.3f'%(k.plx_fit.median(),y.std(),k.plx_fit.min(),k.plx_fit.max(),k.plx_sd.median())); print('P %.0f to %.0f'%(k.P.min(),k.P.max()),'a %.2f to %.2f'%(k.a.min(),k.a.max()),'planted mass %.2f, inside 95%% range %d of %d, median of medians %.2f'%(true,((k.m_lo<true)&(true<k.m_hi)).sum(),len(k),k.m.median()))
