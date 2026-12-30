"""How long is the dip in our own light? The published shape is stretched; and the folded light of the star and of the comparison stars"""
import numpy as np,pandas as pd,lc
from lc import *
sh0=lc.SH.copy(); h0=lc.MO.hours.values
def one(a):
    star,s=a; q=prep(star,s); O=[]
    if q is None: return O
    t=q[0]
    for n in range(int(np.ceil((t[0]-T0)/P)),int((t[-1]-T0)//P)+1):
        c0=T0+n*P
        if dip(q,c0) is None: continue
        g=(np.abs(q[0]-c0)<.6)&q[3]; x=q[0][g]-c0; f=q[1][g]; z=q[2][g]; z=z-np.median(z,0); B=np.column_stack([np.ones(len(x)),x,x**2,x**3,z]); k=np.ones(len(x),bool)
        lc.SH=sh0; m=shape(x,q[4])
        for _ in range(4):
            A=np.column_stack([m,B]); p=np.linalg.lstsq(A[k],f[k],rcond=1e-8)[0]; r=f-A@p; e=mad(r[k]); k=(np.abs(r)<4.5*e)
        rr=(f-B@p[1:])*1e6
        for xi,ri,ki in zip(x,rr,k):
            if ki and abs(xi)<.35: O.append(('fold',s,n,xi*24,ri,e*1e6))
        for u in FS:
            m2=sum(np.interp((x+o*q[4])*24/u,h0,sh0,left=0,right=0) for o in(-.4,-.2,0,.2,.4))/5; A=np.column_stack([m2,B])[k]/e; y=f[k]/e; C=np.linalg.pinv(A.T@A); b=C@A.T@y; O.append(('fit',s,n,u,-b[0]*1e6,C[0,0]**.5*1e6)); O.append(('chi',s,n,u,((y-A@b)**2).sum(),k.sum()))
    return O
FS=np.round(np.arange(.4,3.61,.1),2)
if __name__=='__main__':
    with Pool(9) as p: d=pd.DataFrame(sum(p.map(one,[('T',s) for s in SEC],chunksize=1),[]),columns='kind sector cycle x v e'.split())
    with Pool(9) as p: dc=pd.DataFrame(sum(p.map(one,[(x,s) for x in 'ABCDE' for s in SEC],chunksize=1),[]),columns='kind sector cycle x v e'.split())
    f=d[d.kind=='fit']; R=[]
    for u in FS:
        q=f[f.x==u]; w=1/q.e**2; m=(w*q.v).sum()/w.sum(); c=d[(d.kind=='chi')&(d.x==u)].v.sum()+(w*(q.v-m)**2).sum(); R.append((u,u*1.56,m,w.sum()**-.5,c))
    R=np.array(R); R[:,4]-=R[:,4].min(); np.savetxt('length.csv',R,delimiter=',',fmt='%.3f',header='stretch,hours,ppm,err,delta_chi2',comments='')
    b=R[R[:,4].argmin()]; ok=R[R[:,4]<1]; ok2=R[R[:,4]<4]; print('best length %.1f h (1 sigma %.1f to %.1f, 2 sigma %.1f to %.1f), depth %.0f ppm, points %d'%(b[1],ok[0,1],ok[-1,1],ok2[0,1],ok2[-1,1],b[2],d[(d.kind=='chi')&(d.x==1)].e.sum()))
    r=R[np.abs(R[:,1]-4.1).argmin()]; print('length %.1f h: chi2 worse by %.1f'%(r[1],r[4])); print('published length: chi2 worse than best by %.1f'%R[np.abs(R[:,0]-1).argmin(),4])
    for nm,D in(('fold',d),('fold_comparison',dc)):
        o=D[D.kind=='fold']; O=[]
        for a in np.arange(-7,6.61,.4):
            q=o[(o.x>=a)&(o.x<a+.4)]; w=1/q.e**2; O.append((a+.2,(w*q.v).sum()/w.sum(),w.sum()**-.5))
        pd.DataFrame(O,columns=['hours','ppm','err']).round(2).to_csv(nm+'.csv',index=False)
