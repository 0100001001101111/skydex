# hidden pairs, matching on speed and star mass too, nature of the third stars, heavy companions
import csv,numpy as np
from concurrent.futures import ProcessPoolExecutor
from count import *
from hidhosts import g as hid
m=C['m2'][idk]; u=np.unique(j); inE=np.isin(C['s'][idk],list(E)); z=C['z'][idk]
def f(i): return [(x[0],x[1],x[2]) for x in third(i)]
def show(n,D,J,a,b): print('%-58s %5d stars: seen %3d expected %6.1f ratio %.2f (%.2f to %.2f)'%(n,D.sum(),*ratio(D,J,a,b)))
if __name__=='__main__':
    with ProcessPoolExecutor(8) as p: td=list(p.map(f,idk,chunksize=50)); to=list(p.map(f,io[u],chunksize=200)); th=list(p.map(f,hid,chunksize=50))
    h=lambda t,a=0:np.array([any(x[1]>=a for x in q) for q in t],float); hd,ho,hh=h(td),h(to),h(th)
    base=lambda i:[np.log(C['plx'][i])/.15,C['g'][i]/.5,C['col'][i]/.15,np.sqrt(abs(C['b'][i])),np.log(C['P'][i])/.4]; ou=io[u]
    def near(I,extra=lambda i:[],k=10): return cKDTree(np.array(base(ou)+extra(ou)).T).query(np.array(base(I)+extra(I)).T,k=k)[1]
    Jh=near(hid); A=np.ones(len(hid),bool); show('hidden pairs of normal stars, all',A,Jh,hh,ho); show('hidden pairs, beyond 1000 au',A,Jh,h(th,1e3),h(to,1e3)); mh=C['m2'][hid]
    lo=m<.8
    for n,ex in(('same partners pool, five properties',lambda i:[]),('also speed across the sky',lambda i:[np.log(C['vt'][i]+3)/.25]),('also speed and mass of the star',lambda i:[np.log(C['vt'][i]+3)/.25,C['m1'][i]/.04]),('also speed and height above the main sequence',lambda i:[np.log(C['vt'][i]+3)/.25,C['dM'][i]/.2])):
        J=near(idk,ex); show('ENTRY below 0.8, '+n,lo&inE,J,hd,ho); show('NEW below 0.8, '+n,lo&~inE,J,hd,ho); show('above 1.0, '+n,(m>=1)&(m<2.5),J,hd,ho)
    show('above 1.0, z above 5',(m>=1)&(m<2.5)&(z>5),j_:=np.searchsorted(u,j),hd,ho); show('above 1.0, z 3-5',(m>=1)&(m<2.5)&(z<=5),j_,hd,ho); show('above 1.0, entry',(m>=1)&(m<2.5)&inE,j_,hd,ho); show('above 1.0, new',(m>=1)&(m<2.5)&~inE,j_,hd,ho); show('0.85-1.0',(m>=.85)&(m<1),j_,hd,ho)
    def wd(t,I): 
        o=[(N[q[0][2],8]+5*np.log10(C['plx'][i]/100),N[q[0][2],9]) for q,i in zip(t,I) if q]; o=np.array(o); k=np.isfinite(o[:,1]); return int(((o[:,0]>9.5+3*o[:,1])&k).sum()),int(k.sum()),np.round(np.percentile(o[:,0],[16,50,84]),1)
    print('third stars that are white dwarfs, of those with a colour; absolute G: beside dark',wd([t for t,x in zip(td,lo) if x],idk[lo]),'beside ordinary',wd(to,ou))
    for lab,D in(('entry, below 0.8',lo&inE),('new, below 0.8',lo&~inE)):
        for v0,v1 in((0,30),(30,60),(60,999)): vt=C['vt'][idk]; show(f'{lab}, speed {v0}-{v1} km/s',D&(vt>=v0)&(vt<v1),j_,hd,ho)
