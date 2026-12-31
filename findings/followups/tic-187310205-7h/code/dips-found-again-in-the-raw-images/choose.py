"""Choose the cleaning by planted dips only (100 ppm, 0.7 h, at other periods and start times), never by the real dip. The real one is masked by nothing and not looked at here."""
from k2 import *
from multiprocessing import Pool
import itertools,sys
DAT={c:read(c) for c in(6,17)}
def series(c,ap,dt,pt,nk,plant=None):
    t,F,m,cx,cy=DAT[c]; f=F[:,aps(m)[ap]].sum(1)
    if plant: f=f*(1-1e-4*(abs(ph(t,*plant))<.35/24))
    return t,*clean(t,f,cx,cy,dt=dt,parts=pt,nk=nk)
def job(a):
    c,ap,dt,pt,nk=a; t,r,sd,v=series(*a); rng=np.random.default_rng(1); z=[]; far=abs(ph(t))>.6/24
    for _ in range(300): P=rng.uniform(.25,.36); T=rng.uniform(0,P)+t[0]; z.append(dip(t,r,v&far,P,T)[0])
    k=[]
    for _ in range(5): P=rng.uniform(.27,.32); T=t[0]+rng.uniform(0,P); a_=dip(t,r,v,P,T)[0]; t2,r2,s2,v2=series(*a,plant=(P,T)); k.append(dip(t2,r2,v2,P,T)[0]-a_)
    return a,np.std(z),np.mean(k)
if __name__=='__main__':
    G=[(c,)+g for c in(6,17) for g in itertools.product(('small','main','wide'),(.5,.75,1.),(5,8,12),(9,15))]
    with Pool(9) as p: R=p.map(job,G,chunksize=2)
    for c in(6,17):
        L=sorted([x for x in R if x[0][0]==c],key=lambda x:-x[2]/x[1]); print('campaign',c); [print('  %s noise of a dip %.1f ppm, planted 100 comes back as %.0f -> expected %.1f sigma'%(x[0][1:],x[1],x[2],x[2]/x[1])) for x in L[:5]+L[-2:]]
        open('best%d.txt'%c,'w').write(repr(L[0])+'\n'); 
        al=[(dip(*[(lambda q:(q[0],q[1],q[3]))(series(*x[0]))][0])[0]/x[2]*100,x[1]/x[2]*100) for x in L]; print('  real dip, corrected for the loss: chosen %.0f +- %.0f ppm; all %d settings: %.0f to %.0f, middle %.0f'%(*al[0],len(al),min(a for a,_ in al),max(a for a,_ in al),np.median([a for a,_ in al])))
