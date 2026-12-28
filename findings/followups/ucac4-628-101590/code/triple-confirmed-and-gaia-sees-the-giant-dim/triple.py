"""UCAC4 628-101590 as a triple: Gaia passes, Gaia speeds and my own eclipse times in one fit.
Free: outer orbit, mass of the giant, mass of the pair, light motion/giant motion (beta), start and period of the pair. Also: orbit from Gaia alone, then only the size of the delay."""
import csv,sys,numpy as np
import jf
from jf import load,solve,kepler
from scipy.optimize import least_squares
ID='1870426341519259776';jf.S['a']=(ID,2.0,.2,3.32);AUs=499.00478;SRC='a_cut_2.3'
def get(src=SRC,skip=(),floor=15.,swap=None):
    d=load('a');R=[r for r in csv.DictReader(open(f'gt_{src}.csv')) if int(r['sector']) not in skip];d['S']=[int(r['sector']) for r in R];d['E']=np.array([float(r['cycle']) for r in R]);d['Te']=np.array([float(r['time']) for r in R]);d['se']=np.hypot(np.array([float(r['error']) for r in R])*86400,floor);d['ty']=2000+(d['Te']+2457000-2451545)/365.25-2017.5;return d
def ltt(q,t,M1):
    lP,e,T,w,O,ci,M2=q;P=np.exp(lP);a1=(P*P*(M1+M2))**(1/3)*M2/(M1+M2);E=kepler(2*np.pi*((t-T)/P%1),e);x,y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);z=a1*np.sqrt(1-ci*ci)*(x*np.sin(w)+y*np.cos(w));return -z*M1/M2*AUs,z*AUs
def etv(q,d,M1,size=1.):
    l=size*ltt(q,d['ty'],M1)[0];A=np.array([np.ones(len(d['E'])),d['E']]).T/d['se'][:,None];y=((d['Te']-2433.4)*86400-l)/d['se'];p=np.linalg.lstsq(A,y,rcond=None)[0];return y-A@p,p
lo=np.array([np.log(2.8),0,-9,-20,-20,-.9999,.05,.2,0]);hi=np.array([np.log(4),.9,9,20,20,.9999,9,9,1.4]);xs=np.array([.02,.05,.1,.2,.1,.05,.1,.1,.05])
def fit(d,starts,fix={},use=(1,1,1),nf=150):
    b=None;fr=[i for i in range(9) if i not in fix]
    for x0 in starts:
        x0=np.array(x0,float)
        for i,v in fix.items():x0[i]=v
        def f(z):
            x=x0.copy();x[fr]=z;s=solve(x[:7],d,x[7],x[8]);return np.r_[s[0]*use[0],s[1]*use[1],etv(x[:7],d,x[7])[0]*use[2]]
        r=least_squares(f,np.clip(x0[fr],lo[fr]+1e-6,hi[fr]-1e-6),bounds=(lo[fr],hi[fr]),x_scale=xs[fr],max_nfev=nf);x=x0.copy();x[fr]=r.x
        if b is None or 2*r.cost<b[0]:b=(2*r.cost,x,r.jac,fr)
    return b
def rand(seed,n=5):
    rng=np.random.default_rng(seed);return [[np.log(rng.uniform(3.1,3.5)),rng.uniform(.1,.5),rng.uniform(-1.7,1.7),rng.uniform(0,6.28),rng.uniform(0,6.28),rng.uniform(-.4,.4),2.,2.,1.] for _ in range(n)]
def one(s):
    d=get();d['ja'],d['jv']=.06,.3;b=fit(d,rand(s),fix={7:2.,8:1.},use=(1,1,0),nf=60);return b[0],tuple(b[1])
def noise(d,x):
    for key,i,n in(('ja',0,len(d['y'])-9),('jv',1,len(d['v'])-3)):
        for j in np.r_[0,np.geomspace(.003,3,200)]:
            d[key]=j
            if np.sum(solve(x[:7],d,x[7],x[8])[i]**2)<=n:break
def err(b):
    J=b[2];C=np.linalg.inv(J.T@J);e=np.zeros(9);e[b[3]]=np.sqrt(np.diag(C));return e
def show(d,b):
    x=b[1];e=err(b);s=solve(x[:7],d,x[7],x[8]);r,p=etv(x[:7],d,x[7]);return 'chi2 %.1f (positions %.1f/%d speeds %.1f/%d eclipses %.1f/%d) P %.1f+-%.1f d e %.3f+-%.3f tilt %.1f K %.2f parallax %.3f+%.3f | pair %.2f+-%.2f giant %.2f+-%.2f light motion %.3f+-%.3f | pair period %.7f'%(b[0],np.sum(s[0]**2),len(s[0]),np.sum(s[1]**2),len(s[1]),np.sum(r**2),len(r),np.exp(x[0])*365.25,np.exp(x[0])*e[0]*365.25,x[1],e[1],np.degrees(np.arccos(x[5])),s[4],s[2][4],d['zp'],x[6],e[6],x[7],e[7],x[8],e[8],p[1]/86400)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(6) as p:X=sorted(p.map(one,range(12),chunksize=1))
    print('starts',[round(x[0],1) for x in X[:6]]);d=get();x=np.array(X[0][1]);noise(d,x);b=fit(d,[x],fix={7:2.,8:1.},use=(1,1,0));noise(d,b[1]);b=fit(d,[b[1]],fix={7:2.,8:1.},use=(1,1,0));print('extra noise %.3f mas %.2f km/s'%(d['ja'],d['jv']));print('Gaia alone, giant 2.0:',show(d,b));g=b[1]
    # delay size with the orbit of Gaia alone
    sun=ltt(g[:7],d['ty'],2.)[1];A=np.array([np.ones(len(d['E'])),d['E'],-sun]).T/d['se'][:,None];y=(d['Te']-2433.4)*86400/d['se'];p=np.linalg.lstsq(A,y,rcond=None)[0];C=np.linalg.inv(A.T@A);r=y-A@p;c0=np.sum((y-A[:,:2]@np.linalg.lstsq(A[:,:2],y,rcond=None)[0])**2)
    A3=np.c_[A[:,:2],d['E']**2/d['se']/1e5];c2=np.sum((y-A3@np.linalg.lstsq(A3,y,rcond=None)[0])**2)
    print('pair moves %.3f +- %.3f of the giant; chi2 %.2f for %d; steady clock %.0f; drifting clock %.0f; leftovers s %s'%(p[2],C[2,2]**.5,r@r,len(y)-3,c0,c2,np.round(r*d['se']).tolist()));np.save('oc.npy',np.array([d['Te'],y*d['se']-A[:,:2]@p[:2]*d['se'],d['se'],r*d['se']]))
    b=fit(d,[g]);print('all together:',show(d,b));np.save('x.npy',np.r_[b[1],d['ja'],d['jv']]);np.save('e.npy',err(b))
    for n,kw in(('clock upside down',0),('small aperture',dict(src='a_cut_1.6')),('QLP times',dict(src='a_qlp_0')),('QLP without 14,15',dict(src='a_qlp_0',skip=(14,15))),('without 14,15',dict(skip=(14,15))),('without 41',dict(skip=(41,))),('without 55',dict(skip=(55,))),('without 75',dict(skip=(75,))),('without 82',dict(skip=(82,)))):
        D=get(**(kw or {}));D['ja'],D['jv']=d['ja'],d['jv']
        if kw==0:
            c=np.polyfit(D['E'],D['Te'],1) ;D['Te']=2*(p[0]/86400+2433.4+p[1]/86400*D['E'])-D['Te']
        bb=fit(D,[b[1],g,np.r_[b[1][:6],2.5,2.,1.]]);print('%-20s'%n,show(D,bb))
