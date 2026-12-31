"""Same visits and nights, but with a made-up star whose true tilt is the published one. Do both methods find it?"""
from why import *
def job(a):
    n,k=a; g=np.random.default_rng(k); s=Star(n); s.rvfit(); K,P,e,f,w=s.rx; p0=s.ast(P,e,f)[2]; j=np.radians(S[n][0]); aa=K*P*86400*np.sqrt(1-e*e)/(2*np.pi*np.sin(j)*AU*1e3)*p0; q=[P,e,f,g.uniform(0,6.28),w,aa,p0]; ra,de=pos(s.t,q,j)
    s.y=p0*s.pf+ra*s.sn+de*s.cs+g.normal(0,s.s); s.rv=K*rvshape(s.rt,P,e,f,w)+g.normal(0,np.hypot(s.re,s.j)); s.j=0; x,_,_,_=s.rvfit(); K1,P1,e1,f1,_=x; _,a1,p1,i1=s.ast(P1,e1,f1); si=K1*P1*86400*np.sqrt(1-e1*e1)/(2*np.pi*a1/p1*AU*1e3); b=min((s.fit(np.radians(z),True) for z in (i1,180-i1)),key=lambda o:o.cost); return n,si,np.degrees(np.arccos(np.cos(b.x[7])))
if __name__=='__main__':
    with Pool(9) as p: R=p.map(job,[(n,k) for n in S for k in range(20)],chunksize=1)
    for n in S: a=np.array([r[1:] for r in R if r[0]==n]); print('%s planted %.2f (sin %.4f): A) sin %.4f +- %.4f, B) tilt %.2f +- %.2f'%(n,S[n][0],np.sin(np.radians(S[n][0])),a[:,0].mean(),a[:,0].std(),a[:,1].mean(),a[:,1].std()))
