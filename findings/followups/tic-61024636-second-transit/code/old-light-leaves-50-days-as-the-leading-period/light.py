"""SuperWASP light of the star against its neighbours: every exposure is corrected with the median of 80 comparison stars, then 20-minute means are taken and the level of each camera's other nights is removed. Same treatment for 60 control stars. Writes bins.npz"""
import numpy as np,glob,sys
from multiprocessing import Pool
from astropy.io import fits
import pandas as pd
COL=sys.argv[1] if len(sys.argv)>1 else 'TAMFLUX2'; NPC=int(sys.argv[2]) if len(sys.argv)>2 else 0
T='1SWASP J190510.74-421319.3'
S=pd.read_csv('d/stars.csv'); t0=S[S.sourceid==T].iloc[0]
S['sep']=np.hypot((S.ra-t0.ra)*np.cos(np.radians(t0.dec)),S.dec-t0.dec)
def load(s):
    try: d=fits.getdata('wasp/'+s.replace(' ','_')+'.fits')
    except Exception: return None
    f=d[COL].astype(float); ok=(f>0)&np.isfinite(f)
    return s,d['IMAGEID'][ok].astype(str),d['TMID'][ok].astype(float),25-2.5*np.log10(f[ok])
if __name__=='__main__':
    # neighbours: within 0.8 mag, nearest first
    near=S[(abs(S.wasp_mag-t0.wasp_mag)<.8)].sort_values('sep').drop_duplicates('sourceid').sourceid.tolist()[:261]
    with Pool(8) as p: L=[x for x in p.map(load,near) if x]
    im=sorted({i for x in L for i in x[1]}); ix={v:k for k,v in enumerate(im)}; M=np.full((len(L),len(im)),np.nan,dtype=np.float32); tm=np.zeros(len(im))
    for k,(s,i,t,m) in enumerate(L):
        j=np.array([ix[v] for v in i]); M[k,j]=m-np.median(m)
        if k==0: tm[j]=t
        else: tm[j]=np.where(tm[j]==0,t,tm[j])
    cam=np.array([v[:3] for v in im]); tb=2453005.5+tm/86400+65.2/86400-2457000   # HJD(UTC) -> about BJD_TDB - 2457000
    names=[x[0] for x in L]; print(len(L),'stars',len(im),'images; cameras',{c:int((cam==c).sum()) for c in np.unique(cam)}); assert names[0]==T
    for c in np.unique(cam): M[:,cam==c]-=np.nanmedian(M[:,cam==c],axis=1)[:,None]
    noise=1.4826*np.nanmedian(abs(M-np.nanmedian(M,axis=0)),axis=1)
    quiet=np.where((noise<np.nanmedian(noise)*1.2)&(np.arange(len(L))>60))[0][:80]     # comparison stars are never control stars
    ens=np.nanmedian(M[quiet],axis=0); R=M[:61]-ens; good=np.isfinite(M[quiet]).sum(0)>=30; print('comparison stars',len(quiet))
    b=np.floor(tb*72).astype(int); key=np.array([f'{c}|{x}' for c,x in zip(cam,b)]); u,inv=np.unique(key,return_inverse=True)
    out=np.full((61,len(u)),np.nan); n=np.zeros((61,len(u)),int); tt=np.array([tb[inv==k].mean() for k in range(len(u))]); cc=np.array([v[:3] for v in u])
    order=np.argsort(inv); cuts=np.searchsorted(inv[order],np.arange(len(u)+1))
    for k in range(len(u)):
        q=order[cuts[k]:cuts[k+1]]; q=q[good[q]]
        if len(q): n[:,k]=np.isfinite(R[:,q]).sum(1); out[:,k]=np.nanmedian(R[:,q],axis=1)
    out[n<2]=np.nan
    # second step: trends shared by the comparison stars (principal components of their 20-minute means, camera and season apart) are fitted to each star and removed
    Q=np.full((len(quiet),len(u)),np.nan)
    RQ=M[quiet]-ens
    for k in range(len(u)):
        q=order[cuts[k]:cuts[k+1]]; q=q[good[q]]
        if len(q): Q[:,k]=np.nanmedian(RQ[:,q],axis=1)
    bad=np.nanmedian(abs(Q-np.nanmedian(Q,axis=1)[:,None]),axis=0)*1.4826e3        # how unruly the comparison stars were in each 20 minutes
    grp=cc.astype(int)*10+(tt>-2900); final=out.copy(); lost=np.full(len(u),np.nan)
    for g in np.unique(grp):
        i=np.where((grp==g)&np.isfinite(Q).all(0))[0]
        final[:,grp==g]-=np.nanmedian(out[:,grp==g],axis=1)[:,None]
        if NPC==0 or len(i)<100: continue
        A=Q[:,i]-np.median(Q[:,i],axis=1)[:,None]; A=np.clip(A/(1.4826*np.median(abs(A),axis=1)[:,None]),-4,4); V=np.linalg.svd(A,full_matrices=False)[2][:NPC]
        B=np.c_[V.T*np.sqrt(len(i)),np.ones(len(i))]
        for s in range(61):
            y=out[s,i]; ok=np.isfinite(y)
            if ok.sum()<100: continue
            w=np.ones(ok.sum())
            for _ in range(6):
                c=np.linalg.lstsq(B[ok]*w[:,None],y[ok]*w,rcond=None)[0]; r=y[ok]-B[ok]@c; sg=1.4826*np.median(abs(r)); w=1/np.sqrt(1+(r/(2*sg))**2)
            final[s,i]=y-B@c
    np.savez('bins.npz',t=tt,cam=cc,y=final*1e3,n=n,bad=bad,names=np.array(names[:61]))
    print('columns',COL,'trends removed',NPC)
