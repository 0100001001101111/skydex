"""Sky orbit of 5249484573076025472 from its Gaia passes: period, size, and companion mass with and without the parallax correction."""
import csv,sys,numpy as np
csv.field_size_limit(10**9)
from orbit import *
from scipy.optimize import brentq
from multiprocessing import Pool
d=reduce_epochs(list(csv.DictReader(open('ea/5249484573076025472.csv'))));w=1/d['s'];n=len(w)
m2=lambda f,m1:brentq(lambda m:m**3/(m+m1)**2-f,1e-3,1e3)
def sub(d,g):return {k:v[g] for k,v in d.items()}
b=fit(d);q=(b['P'],b['e'],b['Tp']);S=[q,(b['P']*1.1,b['e'],b['Tp']),(b['P']*.92,.3,b['Tp']),(b['P'],.75,b['Tp'])]
infl=max(1,np.sqrt(b['chi2']/(n-12)))
def boot(s):
    rng=np.random.default_rng(s);A=np.hstack([base(d),orbit_cols(d,*q)]);y=A@b['lin']+rng.permutation((d['y']-A@b['lin'])*w)/w
    r=fit(dict(d,y=y),starts=S);return r['P'],r['e'],r['a0'],r['plx'],r['inc']
def pick(s):
    # resample whole passes
    rng=np.random.default_rng(s);r=fit(sub(d,np.sort(rng.integers(0,n,n))),starts=S);return r['P'],r['e'],r['a0'],r['plx'],r['inc']
if __name__=='__main__':
    c1=lsq(base(d),d['y'],w)[1];print(f"passes {n}, chi2 without orbit {c1:.0f}, with orbit {b['chi2']:.0f}; P {b['P']*365.25:.0f} d, e {b['e']:.2f}, size {b['a0']:.3f} mas, tilt {b['inc']:.1f}, parallax {b['plx']:.3f}")
    with Pool(9) as p:
        for nm,f in(('noise shuffled',boot),('passes resampled',pick)):
            R=np.array(p.map(f,range(270),chunksize=6));pc=lambda x:'%.2f (%.2f-%.2f, 95%% %.2f-%.2f)'%tuple(np.percentile(x,[50,16,84,2.5,97.5]));print(nm,'P',pc(R[:,0]*365.25),'e',pc(R[:,1]),'size',pc(R[:,2]),'parallax',pc(R[:,3]))
            for z in(0,.03,.0573):
                for m1 in(.79,.9):
                    M=np.array([m2((a/(x+z))**3/P**2,m1) for P,e,a,x,i in R if x+z>.05]);print(f'   correction {z:.3f}, star {m1}: best {m2((b["a0"]/(b["plx"]+z))**3/b["P"]**2,m1):.2f}, companion',pc(M),'chance above 2.5: %.2f, below 1.38: %.3f, above 2.0: %.2f'%((M>2.5).mean(),(M<1.38).mean(),(M>2).mean()))
        # points of the plot: share of the shuffled fits with a companion heavier than x
        for z,nm in((0,'raw'),(.0573,'corr')):
            M=np.array([m2((a/(x+z))**3/P**2,.79) for P,e,a,x,i in R]);open(f'points_{nm}.csv','w').write('mass,share\n'+''.join(f'{x:.2f},{100*(M>x).mean():.1f}\n' for x in np.arange(1.2,4.51,.05)))
