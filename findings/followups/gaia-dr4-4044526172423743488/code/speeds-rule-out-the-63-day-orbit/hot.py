"""TYC 7401-2235-1: does the speed of the star follow the 62.9-day sky orbit? For a dark companion the size of the sky orbit fixes the speeds, for any mass of the star."""
import jf,csv,numpy as np
jf.S.clear();jf.S['s']=('4044526172423743488',1.93,.1,.1723)
from jf import *
def load2():
    d=load('s');R=[r for r in csv.DictReader(open('rv_4044526172423743488.csv')) if r['radial_velocity']]
    d['tv']=np.array([2010+float(r['obs_time_rv'])/365.25-2017.5 for r in R]);d['v']=np.array([float(r['radial_velocity']) for r in R]);d['sv']=np.array([float(r['radial_velocity_error']) for r in R]);return d
def lin(q):  # q=(P,e,T): sky orbit solved linearly (Thiele-Innes), returns chi2, params
    P,e,T=q;E=kepler(2*np.pi*((d['t']-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);W=1/d['s'];S_,C_=np.sin(d['psi']),np.cos(d['psi'])
    A=np.array([S_,C_,S_*d['t'],C_*d['t'],d['f'],C_*X,S_*X,C_*Y,S_*Y]).T*W[:,None];p=np.linalg.lstsq(A,d['y']*W,rcond=None)[0];r=d['y']*W-A@p;return r@r,p,r
def rvshape(q,p):
    """line-of-sight speed (km/s) of the star from the sky orbit; the sign is open"""
    P,e,T=q;A,B,F,G=p[5:9];w=p[4]+d['zp'];u=(A*A+B*B+F*F+G*G)/2;v=A*G-B*F;a=np.sqrt(u+np.sqrt(max(u*u-v*v,0)));ci=v/a**2;si=np.sqrt(max(1-ci*ci,0));wpO=np.arctan2(B-F,A+G);wmO=np.arctan2(-B-F,A-G);om=(wpO+wmO)/2
    K=2*np.pi*a/w*si/P/np.sqrt(1-e*e)*KM;E=kepler(2*np.pi*((d['tv']-T)/P%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return K*(np.cos(nu+om)+e*np.cos(om)),K,a,np.degrees(np.arccos(ci))
def like(r,extra,out=.05):   # speeds: normal scatter plus 5% wild points (400 km/s wide)
    s=np.hypot(d['sv'],extra);return -2*np.sum(np.log((1-out)*np.exp(-.5*(r/s)**2)/s/2.5066+out/400))
def rvfit(m,extra):
    return min(like(d['v']-m-g,extra) for g in np.arange(-220,160,1.))
def best(P0,eccs,wid=.01):
    b=None
    for e in eccs:
        for f in np.arange(0,1,.1):
            for dp in(-wid/2,0,wid/2):
                r=least_squares(lambda q:lin((q[0],np.clip(q[1],0,.95),q[2]))[2],[P0*(1+dp),e,f*P0],bounds=([P0*(1-wid),0,-9],[P0*(1+wid),.95,9]),x_scale=[P0*.001,.05,P0*.05],max_nfev=40)
                if b is None or 2*r.cost<b[0]:b=(2*r.cost,r.x)
    return b
d=load2()
if __name__=='__main__':
    print('passes',len(d['y']),'speeds',len(d['v']));B0=lin((.1723,0,0))
    out={}
    for nm,P0,ec,wid in(('62.9 d round',62.92,None,.004),('62.9 d',62.92,(.1,.4,.7),.004),('181 d round',181.,None,.03),('181 d',181.,(.1,.5,.8),.03)):
        if ec is None:
            g=[(lin((p/365.25,0,0))[0],p/365.25) for p in np.linspace(P0*(1-wid),P0*(1+wid),200)];c,p_=min(g);q=(p_,0.,0.)
        else:c,q=best(P0/365.25,ec,wid)
        c,p,_=lin(q);m,K,a,inc=rvshape(q,p);out[nm]=(q,p)
        print('%-13s chi2 sky %.1f P %.2f e %.2f size %.3f mas tilt %.0f K %.0f km/s'%(nm,c,q[0]*365.25,q[1],a,inc,K),'| speeds, -2lnL against constant (extra scatter 0, 10, 20, 30 km/s):',' '.join('%+.1f/%+.1f'%tuple(rvfit(s*m,x)-rvfit(0*m,x) for s in(1,-1)) for x in(0,10,20,30)))
    r=d['v'];i=abs(r+30)<60;w=1/d['sv'][i]**2;g=np.sum(w*r[i])/w.sum();print('nine speeds: mean %.1f chi2 %.1f'%(g,np.sum(w*(r[i]-g)**2)),'the other one',r[~i])
    np.save('q.npy',np.r_[out['62.9 d'][0]])
