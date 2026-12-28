"""Dark companion, two equal normal stars, or one normal star: which fits the orbit best? The light of each option fixes beta. Companion mass is free."""
from five import *
import csv
from scipy.optimize import minimize_scalar
from eem import star
G={r['source_id']:r for r in csv.DictReader(open('g4.csv'))}
def rest(k):
    z=np.load(f'five_{k}_1.npz');d=load(k);d['ja'],d['jv']=float(z['ja']),float(z['jv']);return d,z['q'],float(z['c'])
def light(k,m,n):
    r=G[S[k][0]];A=float(r['phot_g_mean_mag'])-float(r['ag'])+5*np.log10((float(r['parallax'])-float(r['tentative_parallax_bias']))/100);return n*10**(-.4*(star(m/n)[0]-A)),A
def go(a):
    k,M1,n=a;d,q,c=rest(k);
    def f(m):
        if n==0:b=1.
        else:
            l=light(k,m,n)[0];b=1-l*(M1+m)/m
        if b<.15:return 999.
        qb=fit(d,M1,[q],beta=b,nf=80)[1];e=np.r_[qb[:6],m];x=fit(d,M1,[e,np.r_[q[:6],m]],M2=m,beta=b,nf=150);return x[0]
    g=np.arange(1.,2.0,.05);y=np.array([f(m) for m in g]);j=int(y.argmin());r=minimize_scalar(f,bounds=(g[max(j-1,0)],g[min(j+1,len(g)-1)]),method='bounded',options=dict(xatol=.004))
    ok=g[y<r.fun+1];l=light(k,r.x,n)[0] if n else 0.;return k,M1,n,r.fun,r.x,ok.min() if len(ok) else r.x,ok.max() if len(ok) else r.x,l,1-l*(M1+r.x)/r.x
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(k,round(S[k][1]+u*S[k][2],3),n) for k in S for u in(-1,0,1) for n in(0,2,1)]
    with Pool(8) as p:X=p.map(go,J,chunksize=1)
    for k in S:
        print(k,'absolute G %.2f'%light(k,1.,2)[1])
        for M1 in dict.fromkeys(x[1] for x in X if x[0]==k):
            c=[x for x in X if x[0]==k and x[1]==M1];d0=c[0][3];print('   star %.2f |'%M1,' | '.join('%s: chi2 %+.1f mass %.2f (%.2f-%.2f) light %.3f beta %.3f'%({0:'dark',1:'one star',2:'two stars'}[x[2]],x[3]-d0,x[4],x[5],x[6],x[7],x[8]) for x in c))
