# sky orbits from Gaia's single visits along the velocity orbit: does the star move as far as the velocities demand? tilt and true mass
import csv,json,os,numpy as np,red
from concurrent.futures import ProcessPoolExecutor
from vel import C,N
H=lambda v:[round(float(x),3) for x in np.percentile(v,[2.5,16,50,84,97.5])]
def XY(b,P,Tp,e):
    M=2*np.pi*(b-Tp)/P; E=M.copy()
    for _ in range(40): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
def lay(d): s,c=np.sin(d['psi']),np.cos(d['psi']); return s,c,np.c_[s,c,d['f'],s*d['t'],c*d['t']],2455197.5+(d['t']+7.5)*365.25-2457000
def wls(Y,y,w): A=Y*w[:,None]; I=np.linalg.pinv(A.T@A); p=I@(A.T@(y*w)); return p,I,(y-Y@p)*w
def fit(d,P,Tp,e):
    s,c,X,b=lay(d); x,z=XY(b,P,Tp,e); Y=np.c_[X,c*x,s*x,c*z,s*z]; n=.05
    for _ in range(40): w=1/np.hypot(d['s'],n); p,I,r=wls(Y,d['y'],w); g=abs(r)<4.5; w=w*g; p,I,r=wls(Y,d['y'],w); n=max(2e-3,n*np.sqrt((r[g]**2).sum()/max(g.sum()-9,1)))
    r0=wls(X,d['y'],w)[2]; return p,I,n,int(g.sum()),(r0**2).sum()-(r**2).sum()
def post(q,Q,a1,ea,om,rng,tied,n=250000):
    I=np.linalg.inv(Q); ci=rng.uniform(-1,1,n); W=rng.uniform(0,2*np.pi,n); a=a1*(1+ea*rng.normal(size=n))/np.sqrt(np.clip(1-ci**2,1e-3,1)) if tied else rng.uniform(0,2.5,n)*a1
    co,so,cW,sW=np.cos(om),np.sin(om),np.cos(W),np.sin(W); m=np.c_[co*cW-so*sW*ci,co*sW+so*cW*ci,-so*cW-co*sW*ci,-so*sW+co*cW*ci]*a[:,None]; l=-.5*np.einsum('ij,jk,ik->i',m-q,I,m-q); p=np.exp(l-l.max()); k=rng.choice(n,4000,p=p/p.sum()); return a[k],np.degrees(np.arccos(ci[k])),-2*l.max()
def comp(m1,P,K,e,si):
    f=1.0361e-7*K**3*P*(1-e*e)**1.5/si**3; m=.5
    for _ in range(300): m=(f*(m1+m)**2)**(1/3)
    return m
def run(s):
    try:
        rng=np.random.default_rng(int(s)%2**31); n=N[s]; g=lambda k:float(n[k] or 0); P,e,K=g('period'),g('eccentricity'),g('semi_amplitude_primary'); eK=g('semi_amplitude_primary_error')/K; om=np.radians(g('arg_periastron')); d,_=red.load('ep/EPOCH_ASTROMETRY.'+s); p,I,ns,Nv,gain=fit(d,P,936.875+g('t_periastron'),e); plx=p[2]; a1=K*P*86400*np.sqrt(1-e*e)/2/np.pi/1.495979e8*plx; q,Q=p[5:],I[5:,5:]
        m1=float(C[s]['m1'] or C[s]['m1_from_colour']); af,i_f,_=post(q,Q,a1,0,om,rng,False); a,i,c2=post(q,Q,a1,eK,om,rng,True); it=np.minimum(i,180-i); m=[comp(m1*(1+.08*rng.normal()),P,K*(1+eK*rng.normal()),e,np.sin(np.radians(x))) for x in it[:1200]]
        wr=[fit(d,P*(1+x),936.875+rng.uniform(0,P),e)[4] for x in rng.uniform(-.05,.05,40) if abs(x)>.004]; c0=q@np.linalg.solve(Q,q)
        # smallest wobble the velocities allow (edge-on) against what is there: chi2 of the best orbit of that size or larger, over the best orbit of any size
        return dict(s=s,N=Nv,noise=ns,gain=gain,wrong=max(wr),a1=a1,err=float(np.sqrt(np.trace(Q)/4)),size=H(af*np.sin(np.radians(i_f))/a1),tot=H(af/a1),tilt=H(it),mass=H(m),chi=c2,min=comp(m1,P,K,e,1.),plx=plx)
    except Exception as x: return dict(s=s,err_=repr(x)[:90])
if __name__=='__main__':
    L=[s for s in C if s in N and os.path.exists('ep/EPOCH_ASTROMETRY.'+s)]
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(run,L))
    json.dump(R,open('sky.json','w'))
    for r in R:
        if 'err_' in r: print(r); continue
        c=C[r['s']]; print(r['s'],'weighed %s'%c['m2'] if c['light'] else 'NOT','P %.2f e %.2f | wobble needed %.3f mas, error %.3f, noise %.3f | gain %.0f wrong %.0f | seen/needed %s | tilt %s mass %s (min %.2f) chi2 %.1f'%(float(c['period_days']),float(c['eccentricity']),r['a1'],r['err'],r['noise'],r['gain'],r['wrong'],r['tot'][1:4],r['tilt'],r['mass'],r['min'],r['chi']))
