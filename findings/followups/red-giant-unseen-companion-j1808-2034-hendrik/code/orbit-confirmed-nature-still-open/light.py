# which companion fits best, for five settings of the giant's surface? point: dark and tiny (black hole). pair: two normal stars. body: dark but with a size (a disc)
import sys,numpy as np
sys.argv=['weigh.py','two','full']
import weigh as W
from scipy.optimize import minimize
from multiprocessing import Pool
XS=[]
for m in('two','dark'): C=np.load(f'w_{m}_full.npy'); XS.append(C[C[:,6].argmax(),:6])
Y0,U0=dict(W.yb),dict(W.ub); SET=['normal','weaker gravity darkening','stronger gravity darkening','half the colour effect','no colour effect']
def job(a):
    v,k=a; h={'half the colour effect':.5,'no colour effect':0.}.get(v,1.); W.yb={b:Y0['g']+(y-Y0['g'])*h for b,y in Y0.items()}; W.ub={b:.72+(u-.72)*h for b,u in U0.items()}; z={'weaker gravity darkening':.7,'stronger gravity darkening':1.35}.get(v,1); W.yb={b:y*z for b,y in W.yb.items()}
    W.mode,W.NC='two',2; W.SCALE=W.RAD=1.
    if k=='point': W.mode,W.NC='dark',0
    if k.startswith('body'): W.SCALE,W.RAD=1e-4/float(k[4:])**2,float(k[4:])
    f=lambda p:(lambda q:-2*q if np.isfinite(q) else 1e9)(W.lp(p)[0]); B=[]
    for x in XS+[np.r_[XS[1][:1],.03,XS[1][2:]]]:
        for st in(1.,.4,.2): S=np.vstack([x]+[x+d*st for d in np.diag([.15,.03,.02,2.,.002,.002])]); r=minimize(f,x,method='Nelder-Mead',options=dict(maxiter=230,initial_simplex=np.clip(S,W.LO+1e-6,W.HI-1e-6))); x=r.x
        B.append((r.fun,tuple(x)))
    c,x=min(B); return v,k,c,W.lp(np.array(x))[1]
if __name__=='__main__':
    J=[(v,s) for v in SET for s in('point','pair','body0.7','body1.0','body1.5','body2.2')]
    with Pool(9) as p: R=p.map(job,J,chunksize=1)
    for v,k,c,b in R: print('%-27s %-8s chi2 %.1f | giant %.2f companion %.2f R %.1f tilt %.0f | BP %.0f G %.0f RP %.0f g %.0f r %.0f'%(v,k,c,b[0],b[1],b[2],b[7],*b[8:]))
