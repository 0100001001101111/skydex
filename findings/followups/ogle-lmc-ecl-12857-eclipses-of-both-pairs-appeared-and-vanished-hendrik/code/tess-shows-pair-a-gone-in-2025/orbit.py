"""Do the two pairs circle each other? Then their eclipses run early and late with one common period and in opposite sense.
Linear test: light = level + depth x shape (per block) + slope of shape x (cos, sin of the outer orbit), each pair on its own. python3 orbit.py 12857"""
import sys,numpy as np
import timing as T
from multiprocessing import Pool
N=T.N; b0,t,y=T.load(); PA,PB=T.PA,T.PB
BL={'12857':[('macho_red',-600,3000),('macho_blue',-600,3000),('ogle3_i',0,3000),('ogle3_i',3000,5000),('ogle4_i',5000,6100),('ogle4_i',6100,7000),('ogle4_i',7000,7700),('ogle4_i',7700,9000)],'20045':[('macho_red',-1500,3000),('macho_blue',-1500,3000),('ogle3_i',0,3000),('ogle3_i',3000,5000),('ogle4_i',5000,6500),('ogle4_i',6500,7200),('ogle4_i',7200,7700),('ogle4_i',7700,8500),('ogle4_i',8500,9500),('ogle4_i',9500,11500)]}[N]
blk=np.full(len(t),-1)
for i,(n,a,b) in enumerate(BL): blk[(b0==n)&(t>=a)&(t<b)]=i
for i in range(len(BL)):
    if (blk==i).sum()<25: blk[blk==i]=-1
K=10
def har(p,k=K): return np.concatenate([[np.cos(2*np.pi*j*p),np.sin(2*np.pi*j*p)] for j in range(1,k+1)]).T
def dhar(p,k=K): return np.concatenate([[-2*np.pi*j*np.sin(2*np.pi*j*p),2*np.pi*j*np.cos(2*np.pi*j*p)] for j in range(1,k+1)]).T
def irls(M,y,it=10,w0=None):
    w=np.ones(len(y)) if w0 is None else w0.copy(); b=w.copy()
    for _ in range(it): c=np.linalg.lstsq(M*w[:,None],y*w,rcond=1e-8)[0]; r=y-M@c; s=1.4826*np.median(np.abs(r*b)); w=b/np.sqrt(1+(r*b/2/s)**2)
    return c,r,w/s
def template(t,y,ref):
    M=np.c_[np.ones(ref.sum()),har(t[ref]/PA),har(t[ref]/PB)]; c,r,_=irls(M,y[ref]); return c[1:1+2*K],c[1+2*K:],r
def design(t,ca,cb,blk):
    sa,sb=har(t/PA)@ca,har(t/PB)@cb; da,db=-(dhar(t/PA)@ca)/PA,-(dhar(t/PB)@cb)/PB   # per day of delay
    u=np.unique(blk); C=[]; na=np.zeros(len(t)); nb=na.copy()
    for i in u: k=(blk==i)*1.; C+= [k,k*sa,k*sb]
    return np.array(C).T,sa,sb,da,db,u
def prep(t,y,blk,ref):
    ca,cb,r=template(t,y,ref); M,sa,sb,da,db,u=design(t,ca,cb,blk); w0=np.ones(len(t))
    for i in u: k=blk==i; c,_,_=irls(M[k],y[k]); w0[k]=1/(1.4826*np.median(np.abs(y[k]-M[k]@c)))
    c,r,w=irls(M,y,w0=w0); A=dict(zip(u,c[1::3])); B=dict(zip(u,c[2::3])); fa=np.array([max(A[i],0) for i in blk]); fb=np.array([max(B[i],0) for i in blk])
    x=(t-5000)/1000; L=np.c_[M,fa*da,fa*da*x,fa*da*x*x,fb*db,fb*db*x,fb*db*x*x]; c,r,w=irls(L,y,w0=w0); return L,c,r,w,fa*da,fb*db,A,B,u
def scan(a):
    L,r,w,DA,DB,t,F=a; Q,_=np.linalg.qr(L*w[:,None]); z=r*w; z=z-Q@(Q.T@z); o=[]
    for f in F:
        C,S=np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t); X=np.c_[DA*C,DA*S,DB*C,DB*S]*w[:,None]; X-=Q@(Q.T@X); H=X.T@X; g=X.T@z; H[np.diag_indices(4)]+=1e-9*np.trace(H)
        p=np.linalg.solve(H,g); pa=np.linalg.solve(H[:2,:2],g[:2]); pb=np.linalg.solve(H[2:,2:],g[2:]); 
        # opposite sense, B = -q A
        best=0
        for q in (.4,.6,.8,1,1.25,1.7,2.5): V=np.vstack([np.eye(2),-q*np.eye(2)]); h=V.T@H@V; gg=V.T@g; best=max(best,gg@np.linalg.solve(h,gg))
        o.append((g@p,g[:2]@pa,g[2:]@pb,best,*p))
    return o
FR=np.arange(1/4000,1/12,1/12000/3)
if __name__=='__main__':
    k=blk>=0; t,y,blk=t[k],y[k],blk[k]; ref=np.char.startswith(b0[k],'ogle')&(t>T.S['ref'][0])&(t<T.S['ref'][1])
    L,c,r,w,DA,DB,A,B,u=prep(t,y,blk,ref); print(N,'values',len(t)); 
    for i in u: print('  ',BL[i],'n',(blk==i).sum(),'A %.2f B %.2f scatter %.4f'%(A[i],B[i],1.4826*np.median(np.abs(r[blk==i]))))
    H=np.linalg.inv((L*w[:,None]).T@(L*w[:,None])); print('clock: delays at 5000, per 1000 d, per 1000 d^2, minutes. A',(c[-6:-3]*1440).round(1),'+-',(H.diagonal()[-6:-3]**.5*1440).round(1),'B',(c[-3:]*1440).round(1),'+-',(H.diagonal()[-3:]**.5*1440).round(1))
    print('shape depth',T.N,'free error of a delay, minutes: A %.2f B %.2f'%tuple(1440/np.sqrt((DD*DD*w*w).sum()/2) for DD in (DA,DB)))
    with Pool(9) as p: R=np.array(sum(p.map(scan,[(L,r,w,DA,DB,t,x) for x in np.array_split(FR,27)]),[])); np.save(f'scan_{N}.npy',np.c_[FR,R])
    for nm,j in (('both free',0),('A only',1),('B only',2),('opposite',3)):
        v=R[:,j].copy(); print(nm)
        for _ in range(4): i=v.argmax(); q=R[i,4:]*1440; print('   P %.2f d gain %.1f | A %.1f min phase %.0f, B %.1f min phase %.0f'%(1/FR[i],v[i],np.hypot(q[0],q[1]),np.degrees(np.arctan2(q[1],q[0])),np.hypot(q[2],q[3]),np.degrees(np.arctan2(q[3],q[2])))); v[np.abs(FR-FR[i])<1/3000]=0
