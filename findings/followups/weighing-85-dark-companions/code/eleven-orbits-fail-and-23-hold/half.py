# two failed orbits with something else in the velocities: 5340036987808434560 at 13.10 d (Gaia's position period) and 5090919951080312960
import csv,numpy as np,red
from scipy.optimize import least_squares
from vel import C,N,load,shape
from sky import fit,comp,post,H
NS=[r for r in csv.DictReader(open('nss.csv')) if r['source_id']=='5340036987808434560']
for r in NS: print({k:v[:9] for k,v in r.items() if v and k!='source_id'})
for s,Ps in(('5340036987808434560',(13.1011,)),('5090919951080312960',(5.4044,1.7477))):
    t,v,e=load(s); t=t-1802.5; o=np.argsort(t); print(s,'velocities',[(round(a,1),round(b),round(c)) for a,b,c in zip(t[o],v[o],e[o])]); w=1/np.hypot(e,4)
    for P0 in Ps:
        best=None
        for e0 in(0.05,.3,.6):
            for p0 in np.arange(0,1,.125):
                for w0 in(0,2,4):
                    f=lambda p:(v-p[0]-p[1]*shape(t,P0*(1+p[2]*1e-3),p[3]*P0,min(abs(p[4]),.95),p[5]))*w
                    try: q=least_squares(f,[np.median(v),40,0,t.mean()/P0+p0,e0,w0],loss='soft_l1',max_nfev=60)
                    except Exception: continue
                    if best is None or q.cost<best.cost: best=q
        p=best.x; r=f(p)/w; J=np.sqrt(np.diag(np.linalg.pinv(best.jac.T@best.jac))); m=(v*w*w).sum()/(w*w).sum(); print('  P %.4f+-%.4f K %.1f+-%.1f e %.2f+-%.2f w %.0f v0 %.1f | explains %.3f, rms %.1f km/s, %d points off by more than 25'%(P0*(1+p[2]*1e-3),J[2]*P0*1e-3,p[1],J[1],abs(p[4]),J[4],np.degrees(p[5])%360,p[0],1-((r*w)**2).sum()/(((v-m)*w)**2).sum(),r.std(),(abs(r)>25).sum()))
        rng=np.random.default_rng(3); b=[]
        P=P0*(1+p[2]*1e-3); d,_=red.load('ep/EPOCH_ASTROMETRY.'+s); K,ec,om,Tp=abs(p[1]),min(abs(p[4]),.95),p[5]+(np.pi if p[1]<0 else 0),p[3]*P0; q,I,ns,Nv,g=fit(d,P,Tp,ec); a1=K*P*86400*np.sqrt(1-ec*ec)/2/np.pi/1.495979e8*q[2]; af,i_f,_=post(q[5:],I[5:,5:],a1,0,om,rng,False); a,i,c2=post(q[5:],I[5:,5:],a1,J[1]/K,om,rng,True); it=np.minimum(i,180-i); M=float(C[s]['m1_from_colour']); wr=max(fit(d,P*(1+x),Tp,ec)[4] for x in rng.uniform(-.05,.05,40) if abs(x)>.005)
        print('  sky: gain %.0f (wrong periods up to %.0f), wobble needed %.3f mas; seen/needed'%(g,wr,a1),H(af*np.sin(np.radians(i_f))/a1),'tilt',H(it),'chi2 %.1f'%c2,'companion %.2f (edge-on %.2f), star %.2f'%(comp(M,P,K,ec,np.sin(np.radians(np.median(it)))),comp(M,P,K,ec,1.),M))
