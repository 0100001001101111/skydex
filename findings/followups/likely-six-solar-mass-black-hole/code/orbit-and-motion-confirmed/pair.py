"""Can a pair (or four) of normal stars make the wobble? And: how often does a planted pair look as heavy as the real one? Influence of single visits."""
from mass import *
MG=lambda m:np.interp(m,[.8,1,1.2,1.5,2,2.5,3,4,5,7],[5.9,4.7,4.0,2.9,1.8,1.0,.4,-.4,-1.,-1.9]);H=-.74
def Fpair(m,k,M1=2.7):
    M2=k*m;b=1/(1+10**(.4*(MG(m)-2.5*np.log10(k)-H)));B=M2/(M1+M2);q=max(0,1-b/B);return M2**3/(M1+M2)**2*q**3
def sim(s):
    rng=np.random.default_rng(s);a=A0F*(FT/FB)**(1/3);p=PB.copy();p[-4:]*=a/A0F;s_=np.hypot(d['s'],j1)
    A=np.hstack([B0,orbit_cols(d,BB[1]/365.25,BB[2],BB[3]*BB[1]/365.25)]);y=A@p+rng.normal(0,s_);b=(1e9,)
    for P in np.arange(147,151,.6):
        for e in(0,.2,.4,.6,.75):
            for ph in np.arange(0,1,.1):
                q,c=chi(P,e,ph,B0,y,d['s'],j1)
                if c<b[0]:b=(c,P,e,ph,q)
    return (campbell(*b[4][-4:])[0]/(b[4][2]+.03))**3/(b[1]/365.25)**2
b=best(B0,.02);BB,PB,j1=b[:4],b[4],.03;A0F=campbell(*PB[-4:])[0];FB=(A0F/(PB[2]+.03))**3/(b[1]/365.25)**2
FT=.6
def ff(m):
    b=best(B0,.02,m);return (campbell(*b[4][-4:])[0]/(b[4][2]+.03))**3/(b[1]/365.25)**2,b[2]
def lo(i):m=np.ones(n,bool);m[list(i)]=0;return ff(m)
if __name__=='__main__':
    print('best fit F %.2f at e %.1f, size %.3f'%(FB,b[2],A0F));g=np.arange(.8,5,.05)
    for M1 in(1.7,2.7):
        for k in(1,2,3,4):f=[Fpair(m,k,M1) for m in g];print(f'host {M1}: {k} equal normal star(s): largest F {max(f):.2f} at {g[int(np.argmax(f))]:.2f} suns each')
    Z=np.load('chain.npy')[:,6];print('F from positions: 0.1/2.5%',np.nanpercentile(Z,[.1,2.5]).round(2));print('dark companion 2.5% limit for host 0.4, 1.0, 2.7:',[round(m2(np.nanpercentile(Z,2.5),x),2) for x in(.4,1.,2.7)])
    with Pool(9) as p:
        z=np.array(p.map(sim,range(300)));print('planted F 0.6: recovered 50/97.5/max',np.percentile(z,[50,97.5,100]).round(2),'as high as real',np.sum(z>=FB),'/300')
        r=p.map(lo,[(i,) for i in range(n)]);F=np.array([x[0] for x in r]);o=np.argsort(F);print('F without one visit: lowest',F[o[:4]].round(2),'highest',F[o[-3:]].round(2));print('F without the two that lower it most: %.2f (e %.1f)'%lo(o[:2]))
        dr=o[:2]
    m=np.ones(n,bool);m[dr]=0;import mass
    for k_ in('t','y','s','psi','f'):d[k_]=d[k_][m]
    mass.B0=B0[m];zz=np.array(chain(3,9000));print('chain without those two visits: F',np.nanpercentile(zz[:,6],[2.5,16,50]).round(2),'-> companion for host 2.7 at least',round(m2(np.nanpercentile(zz[:,6],2.5),2.7),2))
