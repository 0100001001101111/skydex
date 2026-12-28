"""HD 111406 as a triple: Gaia positions, Gaia speeds, the Tycho-2 position and the eclipse times fitted together. Free: outer orbit, mass of the giant, mass of the pair, and how much less the light moves than the giant (beta)."""
from wide import *
AUs=499.00478
def loadt(floor=15.,skip=None):
    d=loadw('h11');R=list(csv.DictReader(open('times.csv')));R=[r for r in R if skip is None or int(r['sector']) not in skip]
    d['E']=np.array([float(r['cycle']) for r in R]);d['Te']=np.array([float(r['time']) for r in R]);d['se']=np.hypot(np.array([float(r['error']) for r in R])*86400,floor);d['ty']=2000+(d['Te']+2457000-2451545)/365.25-2017.5;return d
def ltt(q,t,M1):
    lP,e,T,w,O,ci,M2=q;P=np.exp(lP);a1=(P*P*(M1+M2))**(1/3)*M2/(M1+M2);E=kepler(2*np.pi*((t-T)/P%1),e);x,y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);z1=a1*np.sqrt(1-ci*ci)*(x*np.sin(w)+y*np.cos(w));return -z1*M1/M2*AUs   # seconds, pair, plus = later
def etv(q,d,M1):
    l=ltt(q,d['ty'],M1);A=np.array([np.ones(len(d['E'])),d['E']]).T/d['se'][:,None];y=((d['Te']-2300)*86400-l)/d['se'];p=np.linalg.lstsq(A,y,rcond=None)[0];return y-A@p,p
def fitt3(d,starts,fix={},use=(1,1,1),nf=200):
    """x = 7 orbit numbers + M1 + beta"""
    b=None;fr=[i for i in range(9) if i not in fix];L=np.array(lo+[.3,.0]);H=np.array(hi+[12.,1.3])
    for x0 in starts:
        x0=np.array(x0,float)
        for i,v in fix.items():x0[i]=v
        def f(z):
            x=x0.copy();x[fr]=z;s=solvew(x[:7],d,x[7],x[8]);return np.r_[s[0]*use[0],s[1]*use[1],etv(x[:7],d,x[7])[0]*use[2]]
        r=least_squares(f,np.clip(x0[fr],L[fr]+1e-6,H[fr]-1e-6),bounds=(L[fr],H[fr]),x_scale=np.array([.05,.05,.2,.2,.1,.05,.1,.1,.05])[fr],max_nfev=nf);x=x0.copy();x[fr]=r.x
        if b is None or 2*r.cost<b[0]:b=(2*r.cost,x)
    return b
def show(d,c,x):
    s=solvew(x[:7],d,x[7],x[8]);e,p=etv(x[:7],d,x[7]);return 'chi2 %.1f (positions %.1f/%d, speeds %.1f/%d, eclipses %.1f/%d) P %.2f yr e %.3f T %.2f tilt %.1f K %.2f parallax %.3f+%.3f | giant %.2f, pair %.2f, light motion %.2f | pair period %.6f d'%(c,np.sum(s[0]**2),len(s[0]),np.sum(s[1]**2),len(s[1]),np.sum(e**2),len(e),np.exp(x[0]),x[1],2017.5+x[2],np.degrees(np.arccos(x[5])),s[4],s[2][4],d['zp'],x[7],x[6],x[8],p[1]/86400)
def seed(a):
    s=a;d=loadt();d['ja'],d['jv']=.06,.2;rng=np.random.default_rng(s);o=[]
    for _ in range(5):
        x=[np.log(rng.uniform(5,16)),rng.uniform(.2,.8),rng.uniform(-6,6),rng.uniform(0,6.28),rng.uniform(0,6.28),rng.uniform(-.3,.3),rng.uniform(1,4),rng.uniform(1.5,4),rng.uniform(.4,1)];c,x=fitt3(d,[x],nf=80);o.append((c,tuple(x)))
    return min(o)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(8) as p:X=sorted(p.map(seed,range(24),chunksize=1))
    print('best starts',[round(x[0],1) for x in X[:8]]);d=loadt();d['ja'],d['jv']=.06,.2;x=np.array(X[0][1])
    for _ in range(3):
        for key,i,n in(('ja',0,len(d['y'])+2-10),('jv',1,len(d['v'])-4)):
            for j in np.r_[0,np.geomspace(.003,3,200)]:
                d[key]=j
                if np.sum(solvew(x[:7],d,x[7],x[8])[i]**2)<=n:break
        c,x=fitt3(d,[x])
    print('noise %.3f mas %.2f km/s'%(d['ja'],d['jv']));print(show(d,c,x));np.save('x.npy',np.r_[x,d['ja'],d['jv'],c]);e,p=etv(x[:7],d,x[7]);print('eclipse leftovers (s)',np.round(e*d['se']).tolist())
    c2,x2=fitt3(d,[x],fix={7:x[7]},use=(1,1,0));print('without eclipses, giant fixed:',show(d,c2,x2))
