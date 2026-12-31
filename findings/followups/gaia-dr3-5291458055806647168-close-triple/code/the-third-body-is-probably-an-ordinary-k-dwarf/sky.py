"""Size of Gaia's wobble from the single passes when the eclipse dates fix period, shape and phase, and the eclipses fix the view (edge-on within a few degrees)."""
import json,numpy as np,red
J=json.load(open('ent/three_body_fit.json')); K=['outer_period_d','outer_e_cos_w','outer_e_sin_w','outer_mean_longitude_rad']; V=np.array([J['parameters'][k]['value'] for k in K]); E=np.array([J['parameters'][k]['error'] for k in K])
d,_=red.load('ast/EPOCH_ASTROMETRY.5291458055806647168'); s,c=np.sin(d['psi']),np.cos(d['psi']); X=np.c_[s,c,d['f'],s*d['t'],c*d['t']]; b=2455197.5+(d['t']+7.5)*365.25-2457000
def path(v,inc,t=b):
    P,h,k,L0=v; e=np.hypot(h,k); w=np.arctan2(k,h); M=L0-w+2*np.pi*(t-2450)/P; U=M.copy()
    for _ in range(40): U=U-(U-e*np.sin(U)-M)/(1-e*np.cos(U))
    x,y=np.cos(U)-e,np.sqrt(1-e*e)*np.sin(U); return x*np.cos(w)-y*np.sin(w),(x*np.sin(w)+y*np.cos(w))*np.cos(np.radians(inc))
def wls(Y,w): A=Y*w[:,None]; C=np.linalg.inv(A.T@A); p=C@(A.T@(yy*w)); return p,C,(yy-Y@p)*w
yy=d['y']
def fit(v,inc,free=False):  # wobble along node direction (sin O, cos O) and across it
    x,z=path(v,inc) if not free else path(v,0.); 
    Y=np.c_[X,x*s,x*c]+0 if not free else np.c_[X,x*s,x*c,z*s,z*c]
    if not free: Y=Y+np.c_[np.zeros((len(s),5)),-z*c,z*s]   # turned by 90 degrees
    n=.1
    for _ in range(30):
        w=1/np.hypot(d['s'],n); p,C,r=wls(Y,w); g=abs(r)<4.5; w=w*g; p,C,r=wls(Y,w); n=max(1e-3,n*np.sqrt((r[g]**2).sum()/max(g.sum()-Y.shape[1],1)))
    r0=wls(X,w)[2]; a=np.hypot(p[5],p[6]); q=p[5:7]/a; return a,np.sqrt(q@C[5:7,5:7]@q),(r**2).sum(),(r0**2).sum(),n,int(g.sum()),p,C
if __name__=='__main__':
    print('single measurements',len(yy))
    for inc in (90,85,95,80,100): a,ea,x2,x0,n,N,p,C=fit(V,inc); print('view %d deg: wobble %.3f +- %.3f mas, direction %.0f deg, parallax %.3f +- %.3f, gain %.1f, extra noise %.3f, N %d'%(inc,a,ea,np.degrees(np.arctan2(p[5],p[6]))%180,p[2],C[2,2]**.5,x0-x2,n,N))
    a,ea,x2,x0,n,N,p,C=fit(V,0,True); print('free view (4 numbers): gain %.1f'%(x0-x2),p[5:].round(3))
    g=np.random.default_rng(1); D=np.array([fit(V+E*g.normal(size=4),g.normal(90,4))[0] for _ in range(200)]); print('with errors of the eclipse fit and view 90+-4: %.3f, spread %.3f'%(D.mean(),D.std()))
    # controls: wrong phase, wrong period
    z=[]; 
    for f in np.arange(.1,1,.1): v=V.copy(); v[3]+=2*np.pi*f; q=fit(v,90); z.append(q[3]-q[2])
    print('gain with the phase turned by 0.1...0.9:',np.round(z,0)); z=[]
    for P in (100,110,120,130,138,152,160,175,190,210): v=V.copy(); v[0]=P; q=fit(v,90); z.append(q[3]-q[2])
    print('gain at wrong periods:',np.round(z,0))
