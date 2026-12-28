"""Orbits longer than the Gaia mission: Gaia DR4 passes + Gaia speeds + the older motion from Hipparcos (Brandt 2021 catalogue, HGCA).
The mean motion 1991-2016 and the Hipparcos motion are two extra pairs of data points. The positions of Hipparcos and Gaia EDR3 are averages over their observing windows."""
from jf import *
from scipy.linalg import cholesky
HG={'h29':dict(hg=(-10.415,16.609),ehg=(.018,.015,.022),hip=(-12.854,14.034),ehip=(.511,.521,.0599),t=1991.35),'h18':dict(hg=(.531,-.189),ehg=(.022,.021,.3026),hip=(-1.517,-1.787),ehip=(.733,.752,-.1645),t=1990.8)}
FL=.05   # mas/yr, allowance for a small turn between the DR4 and EDR3 frames
def loadw(k,hg=True):
    d=load(k);h=HG[k];d['hg']=hg;d['k']=k
    tw=np.linspace(-1.6,1.6,25);d['th']=h['t']+tw-2017.5;d['tg']=np.linspace(2014.6,2017.4,25)-2017.5;d['tw']=tw;d['dT']=2016.-h['t'];d['tn']=np.r_[d['th'],d['tg']]
    d['L']=[]
    for e,fl in((h['ehg'],FL),(h['ehip'],0.)):
        C=np.array([[e[0]**2+fl**2,e[2]*e[0]*e[1]],[e[2]*e[0]*e[1],e[1]**2+fl**2]]);d['L'].append(np.linalg.inv(np.linalg.cholesky(C)))
    d['obs']=[np.array(h['hg']),np.array(h['hip'])];return d
def sky(q,t,M1,beta):
    lP,e,T,w,O,ci,M2=q;P=np.exp(lP);a1=(P*P*(M1+M2))**(1/3)*M2/(M1+M2)*beta;E=kepler(2*np.pi*((t-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);c,s,C,Z=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    return a1*np.array([(c*Z+s*C*ci)*X+(-s*Z+c*C*ci)*Y,(c*C-s*Z*ci)*X+(-s*C-c*Z*ci)*Y])
def solvew(q,d,M1,beta=1.):
    o,rv,K=model(q,d,M1,beta);W=1/np.hypot(d['s'],d['ja']);S_,C_=np.sin(d['psi']),np.cos(d['psi']);zp=d['zp']
    A=np.array([S_,C_,S_*d['t'],C_*d['t'],d['f']+o]).T*W[:,None];y=(d['y']-o*zp)*W
    if d['hg']:
        z=sky(q,d['tn'],M1,beta);h,g=z[:,:25],z[:,25:];tw=d['tw'];v=[(g.mean(1)-h.mean(1))/d['dT'],(h@tw)/(tw@tw)]
        for L,ob,vv in zip(d['L'],d['obs'],v):
            R=np.zeros((2,5));R[0,2]=R[1,3]=1;R[:,4]=vv;A=np.r_[A,L@R];y=np.r_[y,L@(ob-vv*zp)]
    p=np.linalg.lstsq(A,y,rcond=None)[0];r1=y-A@p;w=1/np.hypot(d['sv'],d['jv']);g_=np.sum(w*w*(d['v']-rv))/np.sum(w*w);return r1,(d['v']-rv-g_)*w,p,g_,K
lo=[np.log(5),0,-60,-20,-20,-.9999,.05];hi=[np.log(400),.97,60,20,20,.9999,60]
def fitw(d,M1,starts,M2=None,P=None,beta=1.,nf=150):
    b=None;fr=[i for i in range(7) if not((i==6 and M2 is not None) or (i==0 and P is not None))]
    for q0 in starts:
        q0=np.array(q0,float)
        if M2 is not None:q0[6]=M2
        if P is not None:q0[0]=np.log(P)
        def f(x):
            q=q0.copy();q[fr]=x;s=solvew(q,d,M1,beta);return np.r_[s[0],s[1]]
        l,h=np.array(lo)[fr],np.array(hi)[fr]
        r=least_squares(f,np.clip(q0[fr],l+1e-6,h-1e-6),bounds=(l,h),x_scale=np.array([.05,.05,.2,.2,.1,.05,.1])[fr],max_nfev=nf);q=q0.copy();q[fr]=r.x
        if b is None or 2*r.cost<b[0]:b=(2*r.cost,q)
    return b
def one(a):
    k,seed,hg=a;d=loadw(k,hg);rng=np.random.default_rng(seed);M1=S[k][1];o=[]
    for _ in range(14):
        Pp=np.exp(rng.uniform(np.log(12),np.log(120)));q=[np.log(Pp),rng.uniform(.1,.85),rng.uniform(-8,12),rng.uniform(0,6.28),rng.uniform(0,6.28),rng.uniform(-.9,.9),rng.uniform(.5,1.5)*M1]
        c,q=fitw(d,M1,[q],nf=60);o.append((c,tuple(q)))
    return min(o)
def noisew(d,q,M1):
    for _ in range(3):
        for key,i,n in(('ja',0,len(d['y'])+4*d['hg']-10),('jv',1,len(d['v'])-3)):
            for j in np.r_[0,np.geomspace(.003,3,200)]:
                d[key]=j
                if np.sum(solvew(q,d,M1)[i]**2)<=n:break
        q=fitw(d,M1,[q])[1]
    return q
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(k,s,h) for k in S for h in(True,False) for s in range(9)]
    with Pool(8) as p:X=p.map(one,J,chunksize=1)
    out={}
    for k in S:
        for h in(True,False):
            x=sorted(r for r,j in zip(X,J) if j[0]==k and j[2]==h);d=loadw(k,h);M1=S[k][1];q=noisew(d,np.array(x[0][1]),M1);c,q=fitw(d,M1,[np.array(z[1]) for z in x[:4]]+[q]);s=solvew(q,d,M1)
            print(k,'with Hipparcos' if h else 'Gaia only','passes %d speeds %d noise %.3f mas %.2f km/s chi2 %.1f | P %.1f yr e %.3f T %.2f tilt %.1f K %.2f mean speed %.2f parallax %.3f+%.3f companion %.2f'%(len(d['y']),len(d['v']),d['ja'],d['jv'],c,np.exp(q[0]),q[1],2017.5+q[2],np.degrees(np.arccos(q[5])),s[4],s[3],s[2][4],d['zp'],q[6]),'others',[round(z[0],1) for z in x[:5]],flush=True);np.save(f'q_{k}_{int(h)}.npy',np.r_[q,d['ja'],d['jv'],c])
