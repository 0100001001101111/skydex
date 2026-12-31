"""All data on one round orbit: Gaia positions (line of nodes = largest speed), Keck speeds, Gaia speeds. Period, phase, companion, light."""
import csv,numpy as np
from pos import D,mjd,y,sn,cs,B,noise,orb
from direct import pre,F,E,t as tr,MK,CF,T0
r_=list(csv.DictReader(open('entry/wr142a-nightly-velocities.csv')));tk=np.array([float(x['mjd_utc']) for x in r_]);vk=np.array([float(x['rv_km_s']) for x in r_])
n=noise(124.4);W=1/np.hypot(D[:,4],n);Q0=np.linalg.qr(B*W[:,None])[0];yr=y*W-Q0@(Q0.T@(y*W));c00=yr@yr;TH=np.radians(np.arange(0,180,4.))
def posc(P,ph):   # ph: phase (in periods after MJD 57912) of largest speed away; star then crosses a node
    f=2*np.pi*((mjd-T0)/P-ph);b=(9e9,)
    for th in TH:
        u=sn*np.sin(th)+cs*np.cos(th);v=sn*np.cos(th)-cs*np.sin(th);A=np.c_[u*np.cos(f),v*np.sin(f)]*W[:,None];A=A-Q0@(Q0.T@A);G=A.T@A;z=A.T@yr;q=np.linalg.solve(G,z)
        if abs(q[1])>abs(q[0]):   # the long axis must be the node axis
            j=[(z[0]+s*z[1])/(G[0,0]+G[1,1]+2*s*G[0,1]) for s in(1,-1)];o=[(c00-a*(z[0]+s*z[1]),a,s*a) for a,s in zip(j,(1,-1))];o=min(o);c=o[0];q=o[1:]
        else:c=c00-q@z
        if c<b[0]:b=(c,th,*q)
    return b
def rvc(t,v,e,P,ph):
    f=2*np.pi*((t-T0)/P-ph);A=np.c_[np.cos(f),np.ones(len(t))]/np.reshape(e*np.ones(len(t)),(-1,1));q=np.linalg.lstsq(A,v/e,rcond=None)[0];r=v/e-A@q;return r@r,q[0],np.linalg.inv(A.T@A)[0,0]**.5
if __name__=='__main__':
    P_=np.arange(123.6,125.61,.05);H=np.arange(0,1,.02);C=np.array([[posc(P,h)[0] for h in H[:25]] for P in P_]);C=np.concatenate([C,C],1);K=np.array([[rvc(tk,vk,7.,P,h)[0]+(0 if rvc(tk,vk,7.,P,h)[1]>0 else 99) for h in H] for P in P_])
    def show(X,nm):
        L=np.exp(-(X-X.min())/2);i,j=np.unravel_index(X.argmin(),X.shape);p=L.sum(1)/L.sum();m=p@P_;c=np.cumsum(p);print(nm,'min %.1f at P %.2f phase %.2f; P %.2f +- %.2f (95%% %.2f-%.2f)'%(X.min(),P_[i],H[j],m,(p@(P_-m)**2)**.5,P_[np.searchsorted(c,.025)],P_[np.searchsorted(c,.975)]));return i,j,L
    show(C[:,:25],'positions');show(K,'Keck');i,j,L=show(C+K,'together');print('price of agreement: chi2 +%.1f for 2 shared numbers (period, phase)'%((C+K).min()-C.min()-K.min()))
    # chance: Keck phase moved at random
    X=[(C+np.roll(K,s,1)).min()-C.min()-K.min() for s in range(25)];print('same for Keck phases moved by 0..0.5 (repeats after half a turn):',np.round(X,1))
    P,ph=P_[i],H[j]
    print('Gaia speeds at the phase of the joint orbit (P %.2f, %.2f), no freedom left but the size:'%(P,ph));r=np.random.default_rng(4)
    for sm,deg,nm in CF:
        v,e=pre(F,E,sm,deg,MK[nm]);x=max(1,((v-v.mean())/e).std());_,k,ek=rvc(tr,v,e*x,P,ph);s=np.array([rvc(tr,v[a],e[a]*x,P,ph)[1] for a in (r.permutation(45) for _ in range(3000))]);print('   smooth %2d order %d %-4s K %.0f +- %.0f, shuffled dates larger %.3f'%(sm,deg,nm,k,ek,(s>=k).mean()))
    # size of the orbit from speeds against size of the path of light
    o=np.load('d/post.npy');N=len(o);i0=np.radians(o[:,2]);rr=np.random.default_rng(5);k=rr.normal(40,3.3,N);a1=k*86400*P/(2*np.pi*np.sin(i0))/1.495979e8
    for z in(0,.04):
        a=o[:,1]/(o[:,5]+z);M1=rr.uniform(7,20,N);f=a1**3/(P/365.25)**2;m2=np.full(N,8.)
        for _ in range(200):m2=(f*(M1+m2)**2)**(1/3)
        Bq=m2/(M1+m2);sh=Bq*(1-a/a1);q=lambda v:'%.2f (%.2f to %.2f)'%tuple(np.percentile(v,[50,2.5,97.5]));print('parallax +%.2f: size of light path %s au, star from speeds %s au, companion %s Suns, share of light %s, above 0.29: %.3f'%(z,q(a),q(a1),q(m2),q(sh),(sh>.29).mean()))
