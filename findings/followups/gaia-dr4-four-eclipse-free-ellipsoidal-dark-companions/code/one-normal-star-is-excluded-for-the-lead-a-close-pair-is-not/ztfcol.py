"""Second, independent measure of blue light: ZTF green minus red (years of images) against the Gaia spectrum redward of 650 nm"""
import pair
from pair import *
from scipy.spatial import cKDTree
import glob
N=['oid','ra','dec','clon','clat','fid','field','nobs','medianmag']
A_=pd.concat([pd.DataFrame([l.split()[:9] for l in open(g) if l[0] not in '\\|'],columns=N) for g in glob.glob('zo/*.tbl')]).drop_duplicates('oid').drop(columns=['clon','clat']).astype(float); Z={b:A_[A_.fid==b] for b in(1,2)}; print({b:(len(z),sorted(z.field.unique())) for b,z in Z.items()})
k='A'; p,f,e=load(k); i=np.where(p.source_id==ID[k])[0][0]; r=p.iloc[i]; c=np.cos(np.radians(r.dec)); X=lambda a,d:np.c_[(a-r.ra)*c,d-r.dec]*3600
g0=np.interp(np.arange(408,552),[408,420,440,530,545,552],[0,.7,1,1,.7,0]) # simple outlines of the green and red filters
Tg=np.interp(W,[408,418,440,530,545,552],[0,.7,1,1,.7,0],0,0); Tr=np.interp(W,[560,568,585,715,725,732],[0,.8,1,1,.7,0],0,0); syn=lambda F:-2.5*np.log10((F*Tg*W).sum(1)/(F*Tr*W).sum(1)); O=[]
for fld in sorted(set(Z[1].field)&set(Z[2].field)):
    M_={}
    for b in(1,2):
        z=Z[b][Z[b].field==fld]; d,j=cKDTree(X(z.ra,z.dec)).query(X(p.ra,p.dec)); M_[b]=np.where(d<1,z.medianmag.values[j],np.nan)
    gr=M_[1]-M_[2]; ok=np.isfinite(gr)&(M_[2]>12.8)
    if not np.isfinite(gr[i]): continue      # the lead has both colours in one ZTF field only
    for lo in(500,650):
        pair.RED=W>lo; m=Meter(p,f,e,r); s=m.idx[ok[m.idx]]; C=m.pc(f[s]); t=m.pc(f[i:i+1]); d=(((C-t)/m.sd)**2)[:,:3].sum(1); n=np.argsort(d)[:300]; s=s[n]; C=C[n]; mu=C.mean(0)
        D=lambda q:np.c_[np.ones(len(q)),(q-mu)/m.sd,((q-mu)/m.sd)[:,:3]**2]; w=np.ones(len(s),bool); y=gr[s]
        for _ in range(6): b,*_=np.linalg.lstsq(D(C)[w],y[w],rcond=None); q=y-D(C)@b; sd=1.48*np.median(np.abs(q-np.median(q))); w=np.abs(q)<4*sd
        print('field %d, from redward of %d: %d giants, scatter %.3f; lead g-r %.3f (r %.2f) minus prediction %+.3f; bluer than %d'%(fld,lo,len(s),sd,gr[i],M_[2][i],gr[i]-(D(t)@b)[0],(q>gr[i]-(D(t)@b)[0]).sum()))
        # what a pair would do
        G=f[s]*(f[i][W>650].mean()/f[s][:,W>650].mean(1))[:,None]; P=load('D')
        for ms,n_,av in((3.1,2,2.25),(3.7,2,2.25),(3.7,2,3.05),(4.1,2,2.25),(3.1,1,2.25),(3.1,1,3.05),(3.7,1,3.05)):
            sp,_c=pairspec(k,ms,av,n_,P[:2]); G2=G+sp; q2=y+syn(G2)-syn(G)-D(m.pc(G2))@b; dd=np.median(q2-q); O.append((fld,lo,ms,n_,av,dd)); print('     %.1f x%d A_V %.2f: %+.3f'%(ms,n_,av,dd),end='')
        print()
