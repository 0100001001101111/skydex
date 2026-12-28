"""TIC 295882857: the 2021 bend for every sensible choice of light curve, smoothing and dip width. Full grid in start, period and bend (no local minima)."""
import numpy as np,scipy.sparse as sp,csv
from multiprocessing import Pool
import bend
from bend import *
sparse=lambda W:W
B=np.arange(-36,24.1,3.);S=np.arange(-30,30.1,3.)/1440;Q=np.arange(-10,10.1,2.5)/1440      # bend, start, slope: min at the outer seasons
def grid(O,W,w,Bs=B):
    # chi2 per season is separable given depths fixed: depths solved once per width from the best steady clock, then kept
    lab=np.array([0 if s<30 else 1 if s<50 else 2 for s,_,_ in O]);P=P0;sh=np.arange(-60,60.1,3)/1440;best=None
    c=[np.sum(lin(O,W,s+q*(lab-1),P,w)[0]**2) for s in S for q in Q];i=int(np.argmin(c));s0,q0=[(s,q) for s in S for q in Q][i];dp=lin(O,W,s0+q0*(lab-1),P,w)[1][:2]
    T=np.zeros((3,len(sh)))
    for i,(s,t,y) in enumerate(O):
        o=np.ones((len(t),1));z=W[i]@o
        for j,h in enumerate(sh):
            a,b=shp(t,2321.94+h,P,w);r=W[i]@(y+dp[0]*a+dp[1]*b);r=r-z[:,0]*(z[:,0]@r)/(z[:,0]@z[:,0]);T[lab[i],j]+=r@r
    out=[]
    for bb in Bs:      # season 1 shift = mean of the outer two + bend
        k=[]
        for i0 in range(len(sh)):
            m=(sh[i0]+sh)/2+bb/1440;k.append(np.min(T[0,i0]+T[2]+np.interp(m,sh,T[1],left=1e9,right=1e9)))
        out.append(min(k))
    return np.array(out),dp,T,sh
def job(a):
    src,rad,w0,w=a;O=data(src,rad,w0);W=sparse(bend.white(O))
    c,dp,T,sh=grid(O,W,w);off=[sh[x.argmin()] for x in T];lab=[0 if s<30 else 1 if s<50 else 2 for s,_,_ in O];mod=[]
    for (s,t,y),l in zip(O,lab):u,v=shp(t,2321.94+off[l],P0,w);mod.append(-(dp[0]*u+dp[1]*v))
    W=sparse(bend.white(O,mod));c,dp,T,sh=grid(O,W,w);base=sum(np.sum((W[i]@(y-y.mean()))**2) for i,(s,t,y) in enumerate(O));ok=B[c<c.min()+1]
    return a,B[c.argmin()],ok.min(),ok.max(),np.interp(0,B,c)-c.min(),np.interp(-9.1,B,c)-c.min(),base-c.min(),dp
if __name__=='__main__':
    J=[(s,r,w0,w) for s,r in(('cut',1.6),('cut',2.3)) for w0 in(1.,2.) for w in(.1,.14,.18)]+[('qlp',0,1.,w) for w in(.1,.14,.18)]
    with Pool(8) as p:Z=p.map(job,J,chunksize=1)
    w=csv.writer(open('scan.csv','w'));w.writerow('light_curve aperture_px smoothing_d dip_width_d bend_min low high no_bend_costs bend_9.1_costs dips_gain'.split())
    for a,b,l,h,n,m,g,dp in Z:print(a,'bend %+.0f (%+.0f..%+.0f) | no bend costs %.1f | -9.1 costs %.1f | dips gain %.0f | depths %.0f/%.0f'%(b,l,h,n,m,g,*dp));w.writerow([*a,b,l,h,round(n,1),round(m,1),round(g)])
