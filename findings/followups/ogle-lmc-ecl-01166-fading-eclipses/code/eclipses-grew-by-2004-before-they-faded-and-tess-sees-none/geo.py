"""Two round stars, slightly stretched orbit, tilt changing with time. Fits all ground light + Gaia of one star.
tilt laws: const | lin (cos i = s (t-tc)) | step-free seasons. python3 geo.py 26996"""
import sys,numpy as np,lc
from scipy.optimize import least_squares
from multiprocessing import Pool
def overlap(d,a,b):
    """area shared by discs of radius a,b at distance d"""
    d=np.maximum(d,1e-9); lo=np.minimum(a,b); o=np.where(d<=np.abs(a-b),np.pi*lo**2,0.); k=(d<a+b)&(d>np.abs(a-b)); D=d[k]
    x=np.arccos(np.clip((D*D+a*a-b*b)/(2*D*a),-1,1)); y=np.arccos(np.clip((D*D+b*b-a*a)/(2*D*b),-1,1)); o=np.array(o); o[k]=a*a*x+b*b*y-.5*np.sqrt(np.maximum((-D+a+b)*(D+a-b)*(D-a+b)*(D+a+b),0)); return o
def light(t,T0,P,r1,r2,J,ec,es,ci,L3=0.):
    """T0 = primary mid-eclipse; J = light of star 2 / star 1; ec,es = e cos w, e sin w; ci = cos(tilt)"""
    e=np.hypot(ec,es); w=np.arctan2(es,ec)
    nu0=np.pi/2-w; E0=2*np.arctan2(np.sqrt(1-e)*np.sin(nu0/2),np.sqrt(1+e)*np.cos(nu0/2)); M0=E0-e*np.sin(E0)
    M=M0+2*np.pi*(t-T0)/P; E=M+e*np.sin(M)
    for _ in range(6): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); r=1-e*np.cos(E); s=np.sin(nu+w); si2=1-ci**2
    d=r*np.sqrt(np.maximum(1-s**2*si2,0)); A=overlap(d,r1,r2); f1,f2=1/(1+J),J/(1+J)
    F=1-np.where(s>0,f1*A/(np.pi*r1**2),f2*A/(np.pi*r2**2)); return -2.5*np.log10(np.maximum(F*(1-L3)+L3,.02))
def data(n):
    D=[]
    if n=='26996':
        for b in 'rb': t,y,e=lc.macho(band=b); D.append(('MACHO '+b,t,y,e))
    else: D+=[('OGLE-III I',*lc.ogle(n,'3')),('OGLE-III V',*lc.ogle(n,'3','V'))]
    D+=[('OGLE-IV I',*lc.ogle(n)),('OGLE-IV V',*lc.ogle(n,'4','V')),('Gaia G',*lc.gaia(n))]
    o=[]
    for nm,t,y,e in D:
        y=y-np.median(y); k=(y<.6)&(y>-.15); t,y,e=t[k],y[k],e[k]
        o.append((nm,t,y,e))
    return o
def pack(n):
    D=data(n); t=np.concatenate([d[1] for d in D]); y=np.concatenate([d[2] for d in D]); s=np.concatenate([np.full(len(d[1]),i) for i,d in enumerate(D)]); er=np.zeros(len(t))
    for i,d in enumerate(D):
        p=lc.ph(n,d[1]); o=((p>.08)&(p<.38))|((p>.6)&(p<.92)); sc=1.4826*np.median(np.abs(d[2][o]-np.median(d[2][o]))); er[s==i]=np.maximum(sc,d[3]); y[s==i]-=np.median(d[2][o])
    return D,t,y,er,s
N=sys.argv[1] if len(sys.argv)>1 else '26996'; D,t,y,er,s=pack(N); S=lc.S[N]; n0=len(D)
def tilt(q,law,t):
    x=(t-6000)/3652.5
    return np.full(len(t),q[0]) if law=='const' else q[0]+q[1]*x if law=='lin' else q[0]+q[1]*x+q[2]*x*x
def model(p,law,t,s): return light(t,p[0],p[1],*np.exp(p[2:5]),p[5],p[6],tilt(p[7+n0:],law,t))+p[7:7+n0][s]
def res(p,law): return np.r_[(y-model(p,law,t,s))/er,(np.exp(p[2])/np.exp(p[3])>3)*1.,p[6]/.1,p[4]/1.]
def one(a):
    seed,law=a; g=np.random.default_rng(seed); r=g.uniform(.08,.24,2); k=dict(const=1,lin=2,quad=3)[law]; p=np.r_[S['T0']-round((S['T0']-6000)/S['P'])*S['P'],S['P'],np.log(r),g.uniform(-.6,.2),(S['p2']-.5)*np.pi/2,g.normal(0,.03),np.zeros(n0),[g.uniform(-.2,.2),g.normal(0,.3),g.normal(0,.1)][:k]]
    lo=np.full(len(p),-np.inf); hi=np.full(len(p),np.inf); lo[2:4]=np.log(.02); hi[2:4]=np.log(.4); lo[4]=-3; hi[4]=2; lo[5:7]=-.3; hi[5:7]=.3; lo[7+n0:]=-3; hi[7+n0:]=3; lo[0]=p[0]-.15; hi[0]=p[0]+.15; lo[1]=p[1]-2e-4; hi[1]=p[1]+2e-4; xs=np.r_[.02,1e-5,.1,.1,.2,.02,.03,np.full(n0,.003),[.05,.1,.1][:k]]
    try: f=least_squares(res,p,args=(law,),bounds=(lo,hi),x_scale=xs,loss='soft_l1',f_scale=2.5,max_nfev=150); return 2*f.cost,f.x
    except Exception as e: return 9e9,p
if __name__=='__main__':
    print(N,[(d[0],len(d[1])) for d in D])
    with Pool(9) as p:
        for law in ('const','lin','quad'):
            R=sorted(p.map(one,[(i,law) for i in range(54)],chunksize=1),key=lambda a:a[0]); c,q=R[0]
            print(law,'cost',np.round([r[0] for r in R[:6]],1),'N',len(t),'\n  T0 %.4f P %.6f r1 %.3f r2 %.3f light2/1 %.2f ecosw %.4f esinw %.3f'%(q[0],q[1],*np.exp(q[2:5]),q[5],q[6]),'tilt terms',np.round(q[7+n0:],4))
            np.save(f'd/geo_{N}_{law}.npy',np.array([np.r_[r[0],r[1]] for r in R[:20]]))
            if law!='const':
                T=np.arange(-1100,14000,50.); ci=tilt(q[7+n0:],law,T); sm=np.exp(q[2])+np.exp(q[3]); k=np.abs(ci)<sm; print('  eclipses possible',[round(1995.8+T[i]/365.25,1) for i in (np.flatnonzero(np.diff(k.astype(int)))) ],'deepest %.1f'%(1995.8+T[np.argmin(np.abs(ci))]/365.25))
