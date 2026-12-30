"""Sampling of the forward and backward families (Kepler times, constant tilt in the Kepler years)"""
from nb import *
from fit import res,lo,hi,mut
import emcee,sys
def lp(p):
    if np.any(p<lo) or np.any(p>hi) or p[2]**2+p[3]**2>.6: return -np.inf
    if (mut(p)<90)!=(sys.argv[1]=='forward'): return -np.inf
    return -.5*(res(p)**2).sum()/1.4+np.log(np.sin(np.radians(p[5]))+1e-9)
if __name__=='__main__':
    R=[r for r in json.load(open('fit_1.json')) if r[3] and (r[2]<90)==(sys.argv[1]=='forward') ]; c=R[0][0]; Q=[r[1] for r in R if r[0]<c+12]; rng=np.random.default_rng(3)
    x0=np.array([np.array(Q[i%len(Q)])+rng.normal(size=7)*[.004,.2,.03,.03,.05,1,1] for i in range(32)]); 
    for x in x0: x[6]=(x[6]+180)%360-180
    lo[4],hi[4]=-30,30; lo[6],hi[6]=(-90,90) if sys.argv[1]=='forward' else (-360,360)
    with Pool(4) as pl:
        s=emcee.EnsembleSampler(32,7,lp,pool=pl,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]); s.run_mcmc(x0,int(sys.argv[2]))
    ch=s.get_chain(discard=int(sys.argv[2])//3,thin=10,flat=True); np.save(f'mc_{sys.argv[1]}.npy',ch); print(sys.argv[1],'accept',s.acceptance_fraction.mean().round(2),'tau',s.get_autocorr_time(tol=0).round(0),len(ch))
    print('mC,P3,mutual,e:',[np.percentile(v,[16,50,84]).round(3) for v in(ch[:,0],ch[:,1],[mut(p) for p in ch],np.hypot(ch[:,2],ch[:,3])**2)])
