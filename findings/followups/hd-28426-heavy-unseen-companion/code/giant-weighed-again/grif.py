"""HD 28426: Gaia DR4 positions + speeds + the orbit of Griffin (2006, speeds 1987-2000, ninth catalogue of spectroscopic orbits SB9 no. 2793) as a constraint.
Griffin: P 4037+-61 d, periastron JD 2450696+-68, e 0.228+-0.019, angle 295+-8, K 10.43+-0.18."""
from jf import *
from scipy.optimize import brentq
def pen(q,K):
    P=np.exp(q[0]);T=1997.6756-2017.5   # Griffin's periastron, years from 2017.5
    dT=(q[2]-T)/P;dT=(dT-np.round(dT))*P*365.25;w=(np.degrees(q[3])-295+180)%360-180
    return np.array([(P*365.25-4037)/61,dT/68,(q[1]-.228)/.019,w/8,(K-10.43)/.18])
def gfit(d,M1,starts,M2=None,beta=1.,use=True,nf=150):
    b=None
    for q0 in starts:
        q0=np.array(q0,float)[:7 if M2 is None else 6]
        def f(q):
            Q=q if M2 is None else np.r_[q,M2];s=solve(Q,d,M1,beta);return np.r_[s[0],s[1],pen(Q,s[4]) if use else []]
        n=len(q0);x0=np.clip(q0,np.array(LO[:n])+1e-6,np.array(HI[:n])-1e-6)
        r=least_squares(f,x0,bounds=(LO[:n],HI[:n]),x_scale=[.05,.05,.2,.2,.1,.05,.1][:n],max_nfev=nf)
        if b is None or 2*r.cost<b[0]:b=(2*r.cost,np.r_[r.x,[] if M2 is None else [M2]])
    return b
def prep(k='h28'):
    d=load(k);M1=S[k][1];c,q=fit(d,M1,grid(k,np.random.default_rng(1)),nf=60);q=noise(d,q,M1);return d,q
def go(a):
    lab,M1,z,beta,use=a;d,q=prep()
    if z is not None:d['zp']=z
    c,q=gfit(d,M1,[q],beta=beta,use=use);o=[]
    for n in(1.,9.):
        for s in(-1,1):
            f=lambda m:gfit(d,M1,[q],M2=m,beta=beta,use=use)[0]-c-n;m=q[6]
            while f(m)<0 and abs(m-q[6])<1:m+=s*.03
            o.append(brentq(f,min(m,m-s*.03),max(m,m-s*.03),xtol=.002))
    s=solve(q,d,M1,beta);return '%-34s chi2 %.1f P %.0f d e %.3f tilt %.1f K %.2f parallax %.3f+%.3f companion %.2f (%.2f-%.2f; 3 sigma %.2f-%.2f)'%(lab,c,np.exp(q[0])*365.25,q[1],np.degrees(np.arccos(abs(q[5]))),s[4],s[2][4],d['zp'],q[6],o[0],o[1],o[2],o[3])
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('Gaia only, giant 1.44',1.44,None,1.,False),('with Griffin, giant 1.44',1.44,None,1.,True),('same, raw parallax',1.44,0.,1.,True)]+[('with Griffin, giant %.2f'%m,m,None,1.,True) for m in(1.05,1.15,1.25,1.35,1.45,1.55)]+[('with Griffin, light motion %.2f'%b,1.44,None,b,True) for b in(.94,.965,.98,1.03,1.06)]
    with Pool(8) as p:
        for o in p.imap(go,J):print(o,flush=True)
