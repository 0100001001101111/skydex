"""Star mass from infrared light, one pass left out, planted white dwarfs, and the light test for normal stars"""
from raw import *;from eem import T
import requests
def tm(ra,de):
    t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'II/246/out','-c':f'{ra} {float(de):+}','-c.rs':'3','-out':'Kmag,e_Kmag,Jmag,Qflg'},timeout=60).text;return [a.strip() for a in [l for l in t.splitlines() if l and l[0]!='#'][-1].split('\t')]
def cfg(k):
    d=load(k);n=len(d['y']);b=np.load(f'b_{k}.npy');q=np.median(b[:,[0,1]],0);ja={'4274':0.,'3123':.045}[k];P0=S[k][2]/365.25
    c,q=fit(d,ja,[[P0,e,f*P0] for e in(.2,.5) for f in np.arange(0,1,.125)]);return d,ja,q
def loo(a):
    k,ja,q,i=a;d=load(k);e={x:np.delete(v,i) for x,v in d.items()};c,x=fit(e,ja,[q],40);_,p,_=lin(x,e,ja);a0,_=size(p);z=-float(G[S[k][0]]['tentative_parallax_bias']);return m2((a0/(p[4]+z))**3/x[0]**2,S[k][1])
def plant(a):
    k,ja,q,m,m1,seed=a;d=load(k);rng=np.random.default_rng(seed);c,p,_=lin(q,d,ja);z=-float(G[S[k][0]]['tentative_parallax_bias']);a0,_=size(p);want=(m**3/(m+m1)**2*q[0]**2)**(1/3)*(p[4]+z);p=p.copy();p[5:9]*=want/a0
    E=kepler(2*np.pi*((d['t']-q[2])/q[0]%1),q[1]);X,Y=np.cos(E)-q[1],np.sqrt(1-q[1]**2)*np.sin(E);S_,C_=np.sin(d['psi']),np.cos(d['psi']);d['y']=np.c_[base(d),C_*X,S_*X,C_*Y,S_*Y]@p+rng.normal(size=len(d['y']))*np.hypot(d['s'],ja)
    c,x=fit(d,ja,[q,[q[0]*1.05,q[1],q[2]],[q[0]*.95,q[1],q[2]]],40);_,p,_=lin(x,d,ja);a0,_=size(p);return m2((a0/(p[4]+z))**3/x[0]**2,m1)
if __name__=='__main__':
    for k in S:
        r=G[S[k][0]];d,ja,q=cfg(k);_,p,_=lin(q,d,ja);z=-float(r['tentative_parallax_bias']);w=p[4]+z;f=(size(p)[0]/w)**3/q[0]**2;K=tm(r['ra'],r['dec']);t=T[T[:,3].argsort()];AG=float(r['ag'])
        print(k,'2MASS K',K,'absolute K %.2f'%(float(K[0])+5*np.log10(w/100)));H=[]
        for ak in sorted({0.,max(AG,0)*.13,max(AG,0)*.2}):m=float(np.interp(float(K[0])-ak+5*np.log10(w/100),t[:,3],t[:,0]));H.append(m);print('   dust in K %.2f: star %.2f suns -> companion %.2f'%(ak,m,m2(f,m)))
        with Pool(8) as pp:
            L=pp.map(loo,[(k,ja,q,i) for i in range(len(d['y']))]);print('   one pass left out: companion %.2f to %.2f'%(min(L),max(L)))
            for m1 in sorted({round(H[-1],2),S[k][1]}):
                real=m2(f,m1)
                for m in(1.2,1.35):V=np.array(pp.map(plant,[(k,ja,q,m,m1,s) for s in range(300)],chunksize=5));print('   star %.2f: planted companion %.2f gives %.2f (%.2f to %.2f); as heavy as measured (%.2f) in %.1f%%'%(m1,m,np.median(V),*np.percentile(V,[16,84]),real,100*np.mean(V>=real)))
        # light: largest orbit of the light that normal stars can make
        MG=float(r['phot_g_mean_mag'])-max(AG,0)+5*np.log10(w/100);m1=S[k][1]
        def fphot(m,parts):
            l=sum(10**(-.4*star(x)[0]) for x in parts)/10**(-.4*MG)
            return -9 if l>=.9 else (max(1-l*(m1+m)/m,0)**3*m**3/(m1+m)**2)
        a=max((fphot(m,(m/2,m/2)),m) for m in np.arange(.4,2.5,.02));b=max((fphot(m,(m,)),m) for m in np.arange(.2,2.5,.02));wd=max((fphot(1.38+x,(x,)),x) for x in np.arange(.2,.8,.02))
        print('   absolute G %.2f | mass function of the light: measured %.2f | best for two equal normal stars %.3f (total %.2f), one normal star %.3f (%.2f), white dwarf of 1.38 plus a small star %.2f (%.2f)'%(MG,f,*a,*b,*wd))
        print('   white dwarf plus red dwarf that fit within the light:',[(round(x,2),round(float(brentq(lambda y:fphot(y+x,(x,))-f,.3,6)),2)) for x in(.2,.3,.4) if fphot(6+x,(x,))>f])
