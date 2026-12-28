"""Do Gaia RVS speeds drift with time in quiet neighbour stars? And how much would such a drift change the companion mass?"""
import sys,glob,os
from jf import *
import rv as RV
from final import st
if __name__=='__main__':
    for k in sys.argv[1:]:
        L=[f.split('_')[1][:-4] for f in sorted(glob.glob(f'nb/{k}_*'))][:9];o=[]
        for s in L:
            if not os.path.exists(f'rv_{s}.csv'):continue
            a=np.array([[float(r['obs_time_rv'])/365.25,float(r['radial_velocity']),float(r['radial_velocity_error'])] for r in csv.DictReader(open(f'rv_{s}.csv')) if r['radial_velocity'] not in('','nan') and r['radial_velocity_error'] not in('','nan')])
            if len(a)<10:continue
            a=a[abs(a[:,1]-np.median(a[:,1]))<5*1.4826*np.median(abs(a[:,1]-np.median(a[:,1])))+.3]
            t=a[:,0]-a[:,0].mean();w=1/np.hypot(a[:,2],.1);A=np.array([np.ones(len(t)),t]).T*w[:,None];C=np.linalg.inv(A.T@A);p=C@(A.T@(a[:,1]*w));r=np.std((a[:,1]-p[0]-p[1]*t)*w);o.append((p[1],np.sqrt(C[1,1])*max(1,r),r))
        o=np.array(o);print(k,len(o),'quiet stars: drift (km/s per year)',o[:,0].round(3),'errors',o[:,1].round(3),'weighted mean %.3f'%(np.sum(o[:,0]/o[:,1]**2)/np.sum(1/o[:,1]**2)))
        d=load(k);M=S[k][1];c,q=fit(d,M,grid(k,np.random.default_rng(1)),nf=60);q=noise(d,q,M)
        for s in(-.1,-.05,0,.05,.1):
            n=dict(d,v=d['v']+s*d['tv']);c,qq=fit(n,M,st(q));x=fit(n,M,st(qq),M2=1.38)[0];print(f'   drift {s:+.2f} added: chi2 {c:.1f} companion {qq[6]:.2f} P {np.exp(qq[0]):.1f} gain over 1.38 suns {x-c:.1f}',flush=True)
