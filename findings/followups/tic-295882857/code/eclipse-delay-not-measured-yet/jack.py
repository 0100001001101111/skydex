"""TIC 295882857: which eclipses carry the 2021 shift? Drop each eclipse of sectors 37 and 38 in turn. Also dip width fixed at several values."""
import numpy as np,sys
from multiprocessing import Pool
import bend
from bend import *
import scipy.sparse as sp
dense=bend.white
def white(O,mod=None):return dense(O,mod)
def job(a):
    src,rad,drop,w=a;O=data(src,rad);W=white(O);c,x=fitb(O,W,0.);x=np.array(x);p=lin(O,W,x[0]+0*sea(O),P0+x[1]/300,x[2])[1];M=lambda O:[-(p[0]*shp(t,2321.94+x[0],P0+x[1]/300,x[2])[0]+p[1]*shp(t,2321.94+x[0],P0+x[1]/300,x[2])[1]) for s,t,y in O]
    if drop is not None:
        T=2321.94+drop*P0/2;O=[(s,t[abs(t-T)>.25],y[abs(t-T)>.25]) for s,t,y in O]
    W=white(O,M(O));B=np.arange(-32,12.1,4);v=[]
    for b in B:
        if w:v.append(min(np.sum(lin(O,W,s+b/1440*sea(O),P0+q/300,w)[0]**2) for s in np.arange(-.02,.0201,.003) for q in np.arange(-.015,.0151,.003)))
        else:v.append(fitb(O,W,b/1440)[0])
    v=np.array(v);j=int(np.clip(v.argmin(),1,len(B)-2));q=np.polyfit(B[j-1:j+2]-B[j],v[j-1:j+2],2);return a,B[j]-q[1]/2/q[0],1/np.sqrt(abs(q[0])),v[8]-v.min()
if __name__=='__main__':
    O=data('cut',1.6);N=[n for n in range(-14,34) if any(s in(37,38) and (abs(t-(2321.94+n*P0/2))<.1).sum()>5 for s,t,_ in O)]
    J=[(s,r,None,w) for s,r in(('cut',1.6),('qlp',0)) for w in(.12,.2)]+[(s,r,n,0) for s,r in(('cut',1.6),('qlp',0)) for n in N]
    with Pool(8) as p:Z=p.map(job,J,chunksize=1)
    for z in Z[:4]:print(z[0][0],'width %.2f d: bend %.1f+-%.1f (no bend costs %.1f)'%(z[0][3],*z[1:]))
    for s in('cut','qlp'):print(s,'dropping one eclipse:',['%.1f d %+.1f'%(2321.94+z[0][2]*P0/2,z[1]) for z in Z[4:] if z[0][0]==s])
