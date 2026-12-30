"""How often would visits at random spin phases line up this well? And: any sign that the true period is twice as long?"""
import pandas as pd,numpy as np,json
from scipy.stats import spearmanr,combine_pvalues
R=pd.read_csv('lines_vs_phase.csv'); F=json.load(open('fit.json')); p=F['p']['g']; rng=np.random.default_rng(1)
def g(ph): x=2*np.pi*ph; return p[1]*np.cos(x)+p[2]*np.sin(x)+p[3]*np.cos(2*x)+p[4]*np.sin(2*x)
for nm,v,sg in(('Balmer',R.balmer.values,-1),('He I',R.he.values,1)):
    o=sg*spearmanr(v,g(R.phase.values))[0]; N=20000
    a=np.array([sg*spearmanr(v,g(R.phase.values+np.repeat(rng.random(3),(3,3,2))))[0] for _ in range(N)]); c=np.array([sg*spearmanr(v,g(R.phase.values+s))[0] for s in np.linspace(0,1,1000,endpoint=False)])
    print(f'{nm}: rank correlation with brightness {o:.3f}; three visits at random phases do as well {np.mean(a>=o-1e-9):.4f}; one common random shift {np.mean(c>=o-1e-9):.3f}')
print('fibre brightness, both plates combined (Fisher):',combine_pvalues([2/29,14/256])[1].round(4))
for b in'gr':
    d=pd.read_csv(f'lc_{b}.csv'); t=d.hjd.values-F['T0']; w=1/np.hypot(d.magerr.values,.01); X=[np.ones(len(d))]
    for k in(.5,1,1.5,2): X+=[np.cos(2*np.pi*k*F['f']*t),np.sin(2*np.pi*k*F['f']*t)]
    X=np.array(X).T; C=np.linalg.inv((X*w[:,None]**2).T@X); q=C@((X*w[:,None]**2).T@d.m.values); s=np.sqrt((((d.m-X@q)*w)**2).sum()/(len(d)-9)); print(b,'half-frequency amplitude %.4f ± %.4f mag; main %.4f; 1.5x %.4f'%(np.hypot(q[1],q[2]),C[1,1]**.5*s,np.hypot(q[3],q[4]),np.hypot(q[5],q[6])))
