"""Orbits from the raw Gaia passes alone: period search, best orbit, spread from redrawn passes, no-orbit control, companion mass and the light test"""
import csv,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares,brentq
from orbit import reduce_epochs,kepler
from eem import star
csv.field_size_limit(10**9)
S={'4274':('4274206214370247936',.642,1176.6),'3123':('312367065858785024',.863,1172.7)}
G={r['source_id']:r for r in csv.DictReader(open('g4.csv'))}
def load(k):
    d=reduce_epochs(list(csv.DictReader(open(f'ea/{S[k][0]}.csv'))));d={x:np.array(d[x],float) for x in('t','psi','y','s','f')};return d
def base(d):S_,C_=np.sin(d['psi']),np.cos(d['psi']);return np.array([S_,C_,S_*d['t'],C_*d['t'],d['f']]).T
def lin(q,d,ja=0.):
    P,e,T=q;E=kepler(2*np.pi*((d['t']-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);W=1/np.hypot(d['s'],ja);S_,C_=np.sin(d['psi']),np.cos(d['psi']);A=np.c_[base(d),C_*X,S_*X,C_*Y,S_*Y]*W[:,None];y=d['y']*W;p=np.linalg.lstsq(A,y,rcond=None)[0];r=y-A@p;return r@r,p,r
def size(p):A,B,F,G_=p[5:9];u=(A*A+B*B+F*F+G_*G_)/2;v=A*G_-B*F;a=np.sqrt(u+np.sqrt(max(u*u-v*v,0)));return a,np.degrees(np.arccos(v/a**2))
def fit(d,ja,starts,nf=60):
    b=None
    for q0 in starts:
        r=least_squares(lambda q:lin((q[0],min(max(q[1],0),.95),q[2]),d,ja)[2],q0,bounds=([.02,0,-60],[40,.95,60]),x_scale=[q0[0]*.02,.05,q0[0]*.05],max_nfev=nf)
        if b is None or 2*r.cost<b[0]:b=(2*r.cost,r.x)
    return b
def m2(f,m1):return brentq(lambda m:m**3/(m+m1)**2-f,1e-3,90)
def boot(a):
    k,ja,q,seed=a;d=load(k);rng=np.random.default_rng(seed);i=rng.integers(0,len(d['y']),len(d['y']));e={x:v[i] for x,v in d.items()};c,x=fit(e,ja,[q,[q[0]*1.1,q[1],q[2]],[q[0]*.9,q[1],q[2]]],40);_,p,_=lin(x,e,ja);z=-float(G[S[k][0]]['tentative_parallax_bias']);a0,inc=size(p);return x[0],x[1],a0,p[4]+z,(a0/(p[4]+z))**3/x[0]**2,(a0/p[4])**3/x[0]**2
if __name__=='__main__':
    for k in S:
        d=load(k);M1=S[k][1];r=G[S[k][0]];z=-float(r['tentative_parallax_bias']);n=len(d['y']);W=1/d['s'];A=base(d)*W[:,None];y=d['y']*W;r0=y-A@np.linalg.lstsq(A,y,rcond=None)[0]
        st=lambda P0:[[P0/365.25,e,f*P0/365.25] for e in(.1,.45,.7) for f in np.arange(0,1,.125)]
        c,q=fit(d,0.,st(S[k][2]));ja=0.
        while lin(q,d,ja)[0]>n-12:ja+=.005
        c,q=fit(d,ja,[q]+st(S[k][2]));c,p,_=lin(q,d,ja);a0,inc=size(p);W=1/np.hypot(d['s'],ja);A=base(d)*W[:,None];y=d['y']*W;r0=y-A@np.linalg.lstsq(A,y,rcond=None)[0]
        f=(a0/(p[4]+z))**3/q[0]**2
        print(k,'passes',n,'extra noise %.3f'%ja,'| no orbit chi2 %.0f, orbit %.1f | P %.0f d e %.3f size %.3f mas tilt %.1f parallax %.4f correction %.4f | mass function %.3f companion %.3f (without the correction %.3f)'%(r0@r0,c,q[0]*365.25,q[1],a0,inc,p[4],z,f,m2(f,M1),m2((a0/p[4])**3/q[0]**2,M1)))
        g=np.geomspace(12,4000,3000)/365.25;v=np.array([lin((x,0,0),d,ja)[0] for x in g]);o=v.argsort();pk=[]
        for j in o:
            if all(abs(np.log(g[j]/g[i]))>.06 for i in pk):pk.append(j)
            if len(pk)==5:break
        print('   round orbits: best periods',[(round(float(g[j]*365.25),1),round(float(v[j]))) for j in pk])
        with Pool(8) as pp:B=np.array(pp.map(boot,[(k,ja,q,s) for s in range(300)],chunksize=5))
        np.save(f'b_{k}.npy',B);mm=np.array([m2(x,M1) for x in B[:,4]]);pc=lambda x:'%.3f (%.3f to %.3f; 95%% %.3f to %.3f)'%tuple(np.percentile(x,[50,16,84,2.5,97.5]));print('   redrawn passes: P',pc(B[:,0]*365.25),'e',pc(B[:,1]),'size',pc(B[:,2]),'parallax',pc(B[:,3]),'\n      companion',pc(mm),'share above 1.38: %.0f%%, above 1.44: %.0f%%'%(100*np.mean(mm>1.38),100*np.mean(mm>1.44)))
        print('   other star masses: '+' '.join('%.2f: %.2f'%(m,m2(f,m)) for m in(.4,.5,.56,.6,.65,.7,.8,.863,.95)))
        MG=float(r['phot_g_mean_mag'])-(max(float(r['ag']),0) if k=='3123' else 0)+5*np.log10((p[4]+z)/100);print('   absolute G without dust correction %.2f'%MG)
